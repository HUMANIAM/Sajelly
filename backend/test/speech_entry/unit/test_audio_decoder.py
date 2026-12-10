"""Verify the audio decoder's contract: extract audio in the requested format."""

import io
import math
import tracemalloc
import wave
from array import array
from collections.abc import Callable, Iterator
from contextlib import contextmanager, nullcontext
from unittest.mock import Mock

import av
import pytest
from av.audio.frame import AudioFrame
from src.speech_entry import audio_decoder
from src.speech_entry.audio_decoder import (
    Container,
    DecodedDurationExceeded,
    DecodeFormat,
    DecodeTarget,
    UndecodableRecording,
    decode_to,
)

from sajelly_testing_helpers.recordings import Format, a_video_record, an_audio_record

# WAV formats a caller may request: mono at 24 kHz, and stereo at 16 kHz.
MONO_24K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=1, sample_rate=24_000)
STEREO_16K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=2, sample_rate=16_000)

TEST_DURATION_LIMIT = 10.0  # Generous duration limit for short fixtures.

FULL_SCALE = 32_768  # The largest magnitude of a 16-bit sample.
TONE_LEVEL = 0.5 / math.sqrt(2)  # A sine's RMS level.
TONE_LEVEL_TOLERANCE = 0.001
SILENCE_LEVEL = 0.01  # -40 dBFS: quiet enough to be the gap.


def _level(wav: bytes, start: float, end: float) -> float:
    """The RMS level of a mono 16-bit WAV between two times, of full scale."""
    with wave.open(io.BytesIO(wav), "rb") as audio:
        rate = audio.getframerate()
        audio.setpos(round(start * rate))
        samples = array("h", audio.readframes(round((end - start) * rate)))
    mean_square = sum(sample * sample for sample in samples) / len(samples)
    return math.sqrt(mean_square) / FULL_SCALE


@contextmanager
def _observe_source_duration(
    recording: bytes, monkeypatch: pytest.MonkeyPatch
) -> Iterator[Callable[[], float]]:
    """Observe audio frames requested from the real source, not native read-ahead."""
    consumed_samples = 0
    with av.open(io.BytesIO(recording), mode="r") as source:
        source_sample_rate = source.streams.audio[0].sample_rate
        assert source_sample_rate

        def observe_frames() -> Iterator[AudioFrame]:
            nonlocal consumed_samples
            for frame in source.decode(audio=0):
                assert isinstance(frame, AudioFrame)
                consumed_samples += frame.samples
                yield frame

        observed_source = Mock(
            wraps=source, streams=source.streams, format=source.format
        )
        observed_source.decode.return_value = observe_frames()

        def open_container(
            buffer: io.BytesIO, mode: str, format: str | None = None
        ) -> object:
            if mode == "r":
                return nullcontext(observed_source)
            return av.open(buffer, mode="w", format=format)

        backend = Mock(wraps=av)
        backend.open.side_effect = open_container
        with monkeypatch.context() as patch:
            patch.setattr(audio_decoder, "av", backend)
            yield lambda: consumed_samples / source_sample_rate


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
def test_preserves_sound_and_silence_levels() -> None:
    # Given a WebM recording: a tone for 0.5 s, a 0.5 s silent gap, the tone again
    recording = an_audio_record(
        duration=1.5, expression="if(between(t,0.5,1.0),0,0.5*sin(2*PI*440*t))"
    )

    # When it is decoded to mono WAV
    decoded_recording = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)

    # Then the sound levels are preserved within tolerance
    # and the silent interval remains quiet.
    # Measure within each interval, away from its edges.
    assert _level(decoded_recording.audio, 0.1, 0.4) == pytest.approx(
        TONE_LEVEL, abs=TONE_LEVEL_TOLERANCE
    )
    assert _level(decoded_recording.audio, 0.6, 0.9) < SILENCE_LEVEL
    assert _level(decoded_recording.audio, 1.1, 1.4) == pytest.approx(
        TONE_LEVEL, abs=TONE_LEVEL_TOLERANCE
    )


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "target",
    [
        pytest.param(
            MONO_24K,  # Mono at 24 kHz
            marks=pytest.mark.id("TC-MEDIA-002"),
            id="TC-MEDIA-002",
        ),
        pytest.param(
            STEREO_16K,  # Stereo at 16 kHz
            marks=pytest.mark.id("TC-MEDIA-003"),
            id="TC-MEDIA-003",
        ),
    ],
)
def test_decodes_to_the_requested_format(target: DecodeTarget) -> None:
    # Given a short audio recording and a requested output format
    recording_duration = 0.1
    recording = an_audio_record(duration=recording_duration)

    # When the recording is decoded to the requested format
    decoded_recording = decode_to(recording, target, TEST_DURATION_LIMIT)

    # Then the decoded recording has the requested format
    # and preserves the original duration
    channels, sample_width, sample_rate, duration = _wav_shape(decoded_recording.audio)
    assert channels == target.channels
    assert sample_rate == target.sample_rate
    assert sample_width == 2  # 16-bit PCM uses two bytes per sample.
    assert duration == recording_duration


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    ("format", "expected_container"),
    [
        pytest.param(
            "WebM",
            Container.MATROSKA,
            marks=pytest.mark.id("TC-MEDIA-004"),
            id="TC-MEDIA-004",
        ),
        pytest.param(
            "Ogg",
            Container.OGG,
            marks=pytest.mark.id("TC-MEDIA-005"),
            id="TC-MEDIA-005",
        ),
        pytest.param(
            "WAV",
            Container.WAV,
            marks=pytest.mark.id("TC-MEDIA-006"),
            id="TC-MEDIA-006",
        ),
    ],
)
def test_identifies_source_container(
    format: Format, expected_container: Container
) -> None:
    # Given audio in the selected source container
    recording = an_audio_record(format=format)

    # When decoded to mono WAV
    decoded_recording = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)

    # Then the source container is identified
    assert decoded_recording.container == expected_container


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-007")
def test_rejects_empty_recording() -> None:
    # Given an empty recording
    recording = b""

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-008")
def test_rejects_corrupt_recording() -> None:
    # Given bytes that do not encode a recording
    recording = b"not a recording"

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-009")
def test_rejects_recording_without_audio_track() -> None:
    # Given a video recording with no audio track
    recording = a_video_record(with_audio=False)

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-010")
def test_rejects_recording_without_audio_samples() -> None:
    # Given an audio container with no captured samples
    recording = an_audio_record(duration=0)

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-013")
def test_accepts_audio_below_maximum_decoded_duration() -> None:
    # Given audio one output sample shorter than the decoded duration limit
    recording_duration = 0.1
    recording = an_audio_record(format="WAV", duration=recording_duration)
    one_sample_duration = 1 / MONO_24K.sample_rate  # Duration of one sample in seconds.
    maximum_decoded_duration = recording_duration + one_sample_duration

    # When decoded within the supplied limit
    decoded_recording = decode_to(recording, MONO_24K, maximum_decoded_duration)

    # Then decoding succeeds and preserves the captured duration
    assert _wav_shape(decoded_recording.audio)[3] == recording_duration


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-011")
def test_accepts_audio_at_maximum_decoded_duration() -> None:
    # Given audio exactly at the decoded duration limit
    maximum_decoded_duration = 0.1
    recording = an_audio_record(format="WAV", duration=maximum_decoded_duration)

    # When decoded within the supplied limit
    decoded_recording = decode_to(recording, MONO_24K, maximum_decoded_duration)

    # Then decoding succeeds and preserves the captured duration
    assert _wav_shape(decoded_recording.audio)[3] == maximum_decoded_duration


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-012")
def test_rejects_audio_one_sample_above_maximum_decoded_duration() -> None:
    # Given audio one output sample longer than the decoded duration limit
    recording_duration = 0.1
    recording = an_audio_record(format="WAV", duration=recording_duration)
    one_sample_duration = 1 / MONO_24K.sample_rate  # Duration of one sample in seconds.
    maximum_decoded_duration = recording_duration - one_sample_duration

    # When the recording is decoded with the supplied limit
    # Then decoding raises DecodedDurationExceeded
    with pytest.raises(DecodedDurationExceeded):
        decode_to(recording, MONO_24K, maximum_decoded_duration)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-014")
def test_rejects_without_accumulating_full_decoded_audio() -> None:
    """A tiny duration limit must not allow full decoded output accumulation.

    This measures Python-traced allocations only, including the WAV buffer;
    it does not measure native PyAV/FFmpeg allocations.
    """
    # Given a recording much longer than the supplied decoding limit
    recording_duration = 30.0
    recording = an_audio_record(duration=recording_duration)
    maximum_decoded_duration = 1.0

    # The permitted output is mono 16-bit PCM (two bytes per sample).
    bytes_per_sample = 2
    maximum_decoded_samples = round(maximum_decoded_duration * MONO_24K.sample_rate)
    maximum_decoded_pcm_bytes = maximum_decoded_samples * bytes_per_sample
    overhead_bytes = 256 * 1024  # Provisional allowance for other Python allocations.
    maximum_allocated_bytes = maximum_decoded_pcm_bytes + overhead_bytes

    # When the decoder attempts to decode the recording within the supplied limit
    tracemalloc.start()
    try:
        rejected = False
        try:
            decode_to(recording, MONO_24K, maximum_decoded_duration)
        except DecodedDurationExceeded:
            rejected = True
        _, peak_allocated_bytes = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    # Then the recording is rejected without accumulating the full decoded output
    assert peak_allocated_bytes <= maximum_allocated_bytes, (
        f"Python-traced peak: {peak_allocated_bytes} bytes"
    )
    assert rejected


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-015")
def test_rejects_before_decoding_the_entire_recording(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given a recording much longer than the supplied decoding limit
    recording_duration = 30.0
    recording = an_audio_record(duration=recording_duration)
    maximum_decoded_duration = 1.0

    # Observe the source audio consumed by the decoder.
    with _observe_source_duration(recording, monkeypatch) as consumed_duration:
        # When the decoder attempts to decode within the supplied limit
        with pytest.raises(DecodedDurationExceeded):
            decode_to(recording, MONO_24K, maximum_decoded_duration)

        # Then it rejects the recording before decoding the entire source
        assert 0 < consumed_duration() < recording_duration
