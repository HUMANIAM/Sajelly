"""Verify Sajelly's recording rules (VOICE-005): which recordings it accepts."""

import io
import wave
from collections.abc import Callable

import pytest
from src.speech_entry.errors import ContextValue, SajellyError
from src.speech_entry.service import (
    RecordingTooLarge,
    UnsupportedRecording,
    validate_recording,
)

from sajelly_testing_helpers.recordings import (
    matroska_recording,
    matroska_recording_with_webm_in_void,
    ogg_recording,
    wav_recording,
    webm_recording,
    webm_recording_of_size,
    webm_video_only,
)


def _wav_shape(wav: bytes) -> tuple[int, int, int, float]:
    with wave.open(io.BytesIO(wav), "rb") as audio:
        seconds = audio.getnframes() / audio.getframerate()
        return (
            audio.getnchannels(),
            audio.getsampwidth(),
            audio.getframerate(),
            seconds,
        )


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-01")
def test_accepts_a_webm_recording_as_wav_for_the_model() -> None:
    """A valid recording is decoded to the WAV the audio model takes."""
    # Given a 5-second WebM recording
    recording = webm_recording(5.0)

    # When it is validated
    audio = validate_recording(recording)

    # Then it becomes 16-bit mono WAV at 24 kHz of the same length
    channels, sample_width, rate, seconds = _wav_shape(audio.wav)
    assert (channels, sample_width, rate) == (1, 2, 24_000)
    assert seconds == pytest.approx(5.0, abs=0.05)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "make_recording",
    [
        pytest.param(
            lambda: matroska_recording(1.0),
            marks=pytest.mark.id("TC-VOICE-005-33"),
            id="TC-VOICE-005-33",
        ),
        pytest.param(
            lambda: matroska_recording_with_webm_in_void(1.0),
            marks=pytest.mark.id("TC-VOICE-005-34"),
            id="TC-VOICE-005-34",
        ),
    ],
)
def test_accepts_a_matroska_recording_as_wav_for_the_model(
    make_recording: Callable[[], bytes],
) -> None:
    """Matroska, which WebM is a subset of, is decoded like WebM."""
    # Given a 1-second Matroska recording
    recording = make_recording()

    # When it is validated
    audio = validate_recording(recording)

    # Then it becomes 16-bit mono WAV at 24 kHz of the same length
    channels, sample_width, rate, seconds = _wav_shape(audio.wav)
    assert (channels, sample_width, rate) == (1, 2, 24_000)
    assert seconds == pytest.approx(1.0, abs=0.05)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-03")
def test_accepts_a_recording_exactly_at_the_size_limit() -> None:
    """Exactly 2,000,000 bytes is accepted."""
    # Given a WebM recording of exactly 2,000,000 bytes
    recording = webm_recording_of_size(2_000_000)
    assert len(recording) == 2_000_000

    # When it is validated
    audio = validate_recording(recording)

    # Then it is accepted and decoded
    assert audio.wav[:4] == b"RIFF"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-36")
def test_accepts_a_recording_longer_than_the_retired_length_limit() -> None:
    """Only the size limits a recording: 241 seconds within it is accepted whole."""
    # Given a 241-second WebM recording, past the retired 240-second limit
    recording = webm_recording(241.0)
    assert len(recording) <= 2_000_000

    # When it is validated
    audio = validate_recording(recording)

    # Then it is decoded to WAV of the same length
    _, _, _, seconds = _wav_shape(audio.wav)
    assert seconds == pytest.approx(241.0, abs=0.05)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-04")
def test_rejects_a_recording_over_the_size_limit() -> None:
    """One byte over 2,000,000 is too large, and its size shows more than the limit."""
    # Given a recording of 2,000,001 bytes
    recording = bytes(2_000_001)

    # When it is validated
    # Then it is rejected as too large, its size rounded up past the limit
    with pytest.raises(RecordingTooLarge) as rejected:
        validate_recording(recording)
    assert (rejected.value.size_mb, rejected.value.limit_mb) == (2.1, 2.0)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "make_recording",
    [
        pytest.param(
            lambda: b"",
            marks=pytest.mark.id("TC-VOICE-005-05"),
            id="TC-VOICE-005-05",
        ),
        pytest.param(
            lambda: b"not a recording" * 100,
            marks=pytest.mark.id("TC-VOICE-005-06"),
            id="TC-VOICE-005-06",
        ),
        pytest.param(
            lambda: wav_recording(1.0),
            marks=pytest.mark.id("TC-VOICE-005-07"),
            id="TC-VOICE-005-07",
        ),
        pytest.param(
            lambda: ogg_recording(1.0),
            marks=pytest.mark.id("TC-VOICE-005-08"),
            id="TC-VOICE-005-08",
        ),
        pytest.param(
            # A WebM with an audio track, but no samples in it.
            lambda: webm_recording(0.0),
            marks=pytest.mark.id("TC-VOICE-005-35"),
            id="TC-VOICE-005-35",
        ),
        pytest.param(
            # A WebM with a video track and no audio track.
            lambda: webm_video_only(1.0),
            marks=pytest.mark.id("TC-VOICE-005-37"),
            id="TC-VOICE-005-37",
        ),
    ],
)
def test_rejects_an_unsupported_recording(
    make_recording: Callable[[], bytes],
) -> None:
    """Empty, corrupt, WAV, Ogg, sample-less and video-only recordings are refused."""
    # Given a recording that is not decodable WebM or Matroska audio
    recording = make_recording()

    # When it is validated
    # Then it is rejected as unsupported
    with pytest.raises(UnsupportedRecording):
        validate_recording(recording)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("error", "code", "context", "message"),
    [
        pytest.param(
            RecordingTooLarge(size_mb=2.5),
            "recording_too_large",
            {"size_mb": 2.5, "limit_mb": 2.0},
            "حجم التسجيل ٢٫٥ ميجا، والحد ٢ ميجا. سجّل تاني وخليه أقصر.",  # noqa: RUF001
            marks=pytest.mark.id("TC-VOICE-005-10"),
            id="TC-VOICE-005-10",
        ),
        pytest.param(
            UnsupportedRecording(),
            "unsupported_recording",
            {},
            "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
            marks=pytest.mark.id("TC-VOICE-005-11"),
            id="TC-VOICE-005-11",
        ),
    ],
)
def test_explains_a_refused_recording(
    error: SajellyError, code: str, context: dict[str, ContextValue], message: str
) -> None:
    """A refused recording names its problem, its values and what to do next."""
    # Given a recording refused for its size or format
    # When the refusal is explained in Egyptian Arabic
    explained = (error.code, error.context, error.describe("ar-EG"))

    # Then it has its code, the values it uses, and a message with what to do next
    assert explained == (code, context, message)
