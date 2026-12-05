"""Verify the media capability: decoding a recording to the model's WAV."""

import io
import math
import wave
from array import array
from collections.abc import Callable

import pytest
from src.speech_entry.media import UndecodableRecording, decode_to_wav

from sajelly_testing_helpers.recordings import (
    TONE_AMPLITUDE,
    ogg_recording,
    wav_recording,
    webm_recording,
    webm_tone_with_a_gap,
    webm_video_only,
)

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


@pytest.mark.requirement(None)
@pytest.mark.id("TC-MEDIA-001")
def test_keeps_the_sound_of_a_recording() -> None:
    """Decoding keeps what was said: sound where there was sound, silence between."""
    # Given a WebM recording: a tone for 0.5 s, a 0.5 s silent gap, the tone again
    recording = webm_tone_with_a_gap(tone_seconds=0.5, gap_seconds=0.5)

    # When it is decoded to WAV
    wav = decode_to_wav(recording).audio.wav

    # Then the tone keeps its level, within Opus's loss, and the gap stays quiet;
    # each window keeps 0.1 s from the edges, which a lossy codec blurs
    assert _level(wav, 0.1, 0.4) == pytest.approx(TONE_LEVEL, rel=0.2)
    assert _level(wav, 0.6, 0.9) < SILENCE_LEVEL
    assert _level(wav, 1.1, 1.4) == pytest.approx(TONE_LEVEL, rel=0.2)


@pytest.mark.requirement(None)
@pytest.mark.parametrize(
    ("make_recording", "container"),
    [
        pytest.param(
            lambda: webm_recording(1.0),
            "matroska,webm",
            marks=pytest.mark.id("TC-MEDIA-002"),
            id="TC-MEDIA-002",
        ),
        pytest.param(
            lambda: ogg_recording(1.0),
            "ogg",
            marks=pytest.mark.id("TC-MEDIA-003"),
            id="TC-MEDIA-003",
        ),
        pytest.param(
            lambda: wav_recording(1.0),
            "wav",
            marks=pytest.mark.id("TC-MEDIA-004"),
            id="TC-MEDIA-004",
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
            lambda: b"", marks=pytest.mark.id("TC-MEDIA-005"), id="TC-MEDIA-005"
        ),
        pytest.param(
            lambda: b"not a recording" * 100,
            marks=pytest.mark.id("TC-MEDIA-006"),
            id="TC-MEDIA-006",
        ),
        pytest.param(
            lambda: webm_video_only(1.0),
            marks=pytest.mark.id("TC-MEDIA-007"),
            id="TC-MEDIA-007",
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
