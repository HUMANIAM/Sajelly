"""Verify the media capability: decoding a recording to WAV in a requested format.

The tests speak media's language: decoding, WAV formats, containers, and the
sound over time. Like media's callers, they need no PyAV or FFmpeg names.
"""

import io
import math
import tracemalloc
import wave
from array import array
from collections.abc import Callable

import pytest
from src.speech_entry.media import (
    Container,
    DecodeFormat,
    DecodeTarget,
    DecodedDurationExceeded,
    UndecodableRecording,
    decode_to,
)

from sajelly_testing_helpers.recordings import TONE_AMPLITUDE, a_recording

# WAV formats a caller may request: mono at 24 kHz, and stereo at 16 kHz.
MONO_24K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=1, sample_rate=24_000)
STEREO_16K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=2, sample_rate=16_000)

TEST_DURATION_LIMIT = 10.0  # Generous duration limit for short fixtures.

FULL_SCALE = 32_768  # The largest magnitude of a 16-bit sample.
TONE_LEVEL = TONE_AMPLITUDE / math.sqrt(2)  # A sine's RMS level.
SILENCE_LEVEL = 0.01  # -40 dBFS: quiet enough to be the gap.


def _level(wav: bytes, start: float, end: float) -> float:
    """The RMS level of a mono 16-bit WAV between two times, of full scale."""
    with wave.open(io.BytesIO(wav), "rb") as audio:
        rate = audio.getframerate()
        audio.setpos(round(start * rate))
        samples = array("h", audio.readframes(round((end - start) * rate)))
    mean_square = sum(sample * sample for sample in samples) / len(samples)
    return math.sqrt(mean_square) / FULL_SCALE


def _wav_shape(wav: bytes) -> tuple[int, int, int, float]:
    """A WAV's channels, sample width in bytes, sample rate and seconds."""
    with wave.open(io.BytesIO(wav), "rb") as audio:
        seconds = audio.getnframes() / audio.getframerate()
        return (
            audio.getnchannels(),
            audio.getsampwidth(),
            audio.getframerate(),
            seconds,
        )


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-001")
def test_keeps_the_sound_of_a_recording() -> None:
    """Decoding keeps what was said: sound where there was sound, silence between."""
    # Given a WebM recording: a tone for 0.5 s, a 0.5 s silent gap, the tone again
    recording = a_recording()

    # When it is decoded to mono WAV
    wav = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT).audio

    # Then the tone keeps its level, within Opus's loss, and the gap stays quiet;
    # each window keeps 0.1 s from the edges, which a lossy codec blurs
    assert _level(wav, 0.1, 0.4) == pytest.approx(TONE_LEVEL, rel=0.2)
    assert _level(wav, 0.6, 0.9) < SILENCE_LEVEL
    assert _level(wav, 1.1, 1.4) == pytest.approx(TONE_LEVEL, rel=0.2)


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "wav_format",
    [
        pytest.param(
            MONO_24K,
            marks=pytest.mark.id("TC-MEDIA-002"),
            id="TC-MEDIA-002",
        ),
        pytest.param(
            STEREO_16K,
            marks=pytest.mark.id("TC-MEDIA-003"),
            id="TC-MEDIA-003",
        ),
    ],
)
def test_decodes_to_the_requested_format(wav_format: DecodeTarget) -> None:
    """A recording is decoded to the WAV format asked for, as long as the input."""
    # Given a 1.5-second WebM recording
    recording = a_recording()

    # When it is decoded to the requested format
    wav = decode_to(recording, wav_format, TEST_DURATION_LIMIT).audio

    # Then the WAV has the requested channels and rate, in 16-bit samples, and
    # lasts 1.5 seconds
    channels, sample_width, rate, seconds = _wav_shape(wav)
    assert (channels, rate) == (wav_format.channels, wav_format.sample_rate)
    assert sample_width == 2
    assert seconds == pytest.approx(1.5, abs=0.05)


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    ("make_recording", "container"),
    [
        pytest.param(
            lambda: a_recording(format="WebM"),
            Container.MATROSKA,
            marks=pytest.mark.id("TC-MEDIA-004"),
            id="TC-MEDIA-004",
        ),
        pytest.param(
            lambda: a_recording(format="Ogg"),
            Container.OGG,
            marks=pytest.mark.id("TC-MEDIA-005"),
            id="TC-MEDIA-005",
        ),
        pytest.param(
            lambda: a_recording(format="WAV"),
            Container.WAV,
            marks=pytest.mark.id("TC-MEDIA-006"),
            id="TC-MEDIA-006",
        ),
    ],
)
def test_names_the_container_it_read(
    make_recording: Callable[[], bytes], container: Container
) -> None:
    """A recording is decoded, and the container it came in is named."""
    # Given a recording in a container
    recording = make_recording()

    # When it is decoded
    decoded = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)

    # Then its container is named, and its audio is WAV
    assert (decoded.container, decoded.audio[:4]) == (container, b"RIFF")


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "make_recording",
    [
        pytest.param(
            lambda: b"", marks=pytest.mark.id("TC-MEDIA-007"), id="TC-MEDIA-007"
        ),
        pytest.param(
            lambda: b"not a recording" * 100,
            marks=pytest.mark.id("TC-MEDIA-008"),
            id="TC-MEDIA-008",
        ),
        pytest.param(
            lambda: a_recording(audio="no audio track"),
            marks=pytest.mark.id("TC-MEDIA-009"),
            id="TC-MEDIA-009",
        ),
        pytest.param(
            lambda: a_recording(audio="no samples"),
            marks=pytest.mark.id("TC-MEDIA-010"),
            id="TC-MEDIA-010",
        ),
    ],
)
def test_refuses_what_it_cannot_decode(make_recording: Callable[[], bytes]) -> None:
    """Empty or corrupt bytes, and a recording without audio, cannot be decoded."""
    # Given bytes with no audio to decode
    recording = make_recording()

    # When they are decoded
    # Then decoding fails as undecodable
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "limit_seconds",
    [
        pytest.param(
            1.5 + 1 / 24_000,
            marks=pytest.mark.id("TC-MEDIA-013"),
            id="TC-MEDIA-013",
        ),
        pytest.param(1.5, marks=pytest.mark.id("TC-MEDIA-011"), id="TC-MEDIA-011"),
    ],
)
def test_accepts_audio_within_duration(limit_seconds: float) -> None:
    """Media accepts output below or exactly at the caller's duration limit."""
    # Given 1.5 seconds of sound
    recording = a_recording(format="WAV")

    # When decoded within that duration limit
    decoded = decode_to(recording, MONO_24K, limit_seconds)

    # Then the complete audio is returned
    assert _wav_shape(decoded.audio)[3] == 1.5


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-012")
def test_refuses_audio_over_duration() -> None:
    """Media refuses output one normalized sample over the duration limit."""
    # Given 1.5 seconds of sound and a limit one normalized sample shorter
    recording = a_recording(format="WAV")
    limit_seconds = 1.5 - 1 / 24_000

    # When decoded, then exceeding the limit is reported
    with pytest.raises(DecodedDurationExceeded):
        decode_to(recording, MONO_24K, limit_seconds)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-014")
def test_rejects_without_accumulating_full_decoded_audio() -> None:
    """A tiny duration limit must not allow full decoded output accumulation.

    This measures Python-traced allocations only, including the WAV buffer;
    it does not measure native PyAV/FFmpeg allocations.
    """
    # Given compressed audio expanding to 1,440,000 PCM bytes and a limit of
    # five mono PCM16 samples (10 bytes). Build the fixture before tracing.
    recording = a_recording(duration=30.0)
    limit_seconds = 5 / MONO_24K.sample_rate
    overhead_bytes = 256 * 1024  # Provisional; calibrate against GREEN.

    # When the actual PyAV-backed media capability decodes the recording
    tracemalloc.start()
    try:
        rejected = False
        try:
            decode_to(recording, MONO_24K, limit_seconds)
        except DecodedDurationExceeded:
            rejected = True
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    # Then rejection must occur without accumulating the full decoded output.
    assert peak <= 10 + overhead_bytes, f"Python-traced peak: {peak} bytes"
    assert rejected
