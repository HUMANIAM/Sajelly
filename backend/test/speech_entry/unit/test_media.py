"""Verify the media capability: decoding a recording to the model's WAV.

The tests speak media's language: decoding, the model's audio format, and the
sound over time.
"""

import io
import math
import wave
from array import array
from collections.abc import Callable

import pytest
from src.speech_entry.media import UndecodableRecording, decode_to_wav

from sajelly_testing_helpers.recordings import TONE_AMPLITUDE, a_recording

FULL_SCALE = 32_768  # The largest magnitude of a 16-bit sample.
TONE_LEVEL = TONE_AMPLITUDE / math.sqrt(2)  # A sine's RMS level.
SILENCE_LEVEL = 0.01  # -40 dBFS: quiet enough to be the gap.


def _level(model_wav: bytes, start: float, end: float) -> float:
    """The RMS level of a mono 16-bit WAV between two times, of full scale."""
    with wave.open(io.BytesIO(model_wav), "rb") as audio:
        rate = audio.getframerate()
        audio.setpos(round(start * rate))
        samples = array("h", audio.readframes(round((end - start) * rate)))
    mean_square = sum(sample * sample for sample in samples) / len(samples)
    return math.sqrt(mean_square) / FULL_SCALE


def _wav_shape(model_wav: bytes) -> tuple[int, int, int, float]:
    """A WAV's channels, sample width in bytes, sample rate and seconds."""
    with wave.open(io.BytesIO(model_wav), "rb") as audio:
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

    # When it is decoded to WAV
    model_wav = decode_to_wav(recording).audio.wav

    # Then the tone keeps its level, within Opus's loss, and the gap stays quiet;
    # each window keeps 0.1 s from the edges, which a lossy codec blurs
    assert _level(model_wav, 0.1, 0.4) == pytest.approx(TONE_LEVEL, rel=0.2)
    assert _level(model_wav, 0.6, 0.9) < SILENCE_LEVEL
    assert _level(model_wav, 1.1, 1.4) == pytest.approx(TONE_LEVEL, rel=0.2)


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-002")
def test_converts_to_the_models_wav_of_the_same_length() -> None:
    """Decoding gives the model's 16-bit mono WAV at 24 kHz, as long as the input."""
    # Given a 1.5-second WebM recording
    recording = a_recording()

    # When it is decoded to WAV
    model_wav = decode_to_wav(recording).audio.wav

    # Then it is 16-bit mono at 24 kHz, and lasts 1.5 seconds
    channels, sample_width, rate, seconds = _wav_shape(model_wav)
    assert (channels, sample_width, rate) == (1, 2, 24_000)
    assert seconds == pytest.approx(1.5, abs=0.05)


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    ("make_recording", "container"),
    [
        pytest.param(
            lambda: a_recording(format="WebM"),
            "matroska,webm",
            marks=pytest.mark.id("TC-MEDIA-003"),
            id="TC-MEDIA-003",
        ),
        pytest.param(
            lambda: a_recording(format="Ogg"),
            "ogg",
            marks=pytest.mark.id("TC-MEDIA-004"),
            id="TC-MEDIA-004",
        ),
        pytest.param(
            lambda: a_recording(format="WAV"),
            "wav",
            marks=pytest.mark.id("TC-MEDIA-005"),
            id="TC-MEDIA-005",
        ),
    ],
)
def test_names_the_container_it_read(
    make_recording: Callable[[], bytes], container: str
) -> None:
    """Any container FFmpeg reads is decoded, and named as FFmpeg names it."""
    # Given a recording in a container FFmpeg reads
    recording = make_recording()

    # When it is decoded
    decoded = decode_to_wav(recording)

    # Then the container FFmpeg read is named, and the audio is WAV
    assert (decoded.container, decoded.audio.wav[:4]) == (container, b"RIFF")


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    "make_recording",
    [
        pytest.param(
            lambda: b"", marks=pytest.mark.id("TC-MEDIA-006"), id="TC-MEDIA-006"
        ),
        pytest.param(
            lambda: b"not a recording" * 100,
            marks=pytest.mark.id("TC-MEDIA-007"),
            id="TC-MEDIA-007",
        ),
        pytest.param(
            lambda: a_recording(audio="no audio track"),
            marks=pytest.mark.id("TC-MEDIA-008"),
            id="TC-MEDIA-008",
        ),
        pytest.param(
            lambda: a_recording(audio="no samples"),
            marks=pytest.mark.id("TC-MEDIA-009"),
            id="TC-MEDIA-009",
        ),
    ],
)
def test_refuses_what_it_cannot_decode(make_recording: Callable[[], bytes]) -> None:
    """Empty or corrupt bytes, and a recording without audio, cannot be decoded."""
    # Given bytes FFmpeg cannot decode audio from
    recording = make_recording()

    # When they are decoded
    # Then decoding fails as undecodable
    with pytest.raises(UndecodableRecording):
        decode_to_wav(recording)
