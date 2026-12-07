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


def _accepted(seconds: float) -> str:
    """The outcome of an accepted recording: the model's WAV, of its length."""
    return f"accepted: WAV, 1 channel, 16-bit, 24000 Hz, {seconds:.1f} s"


REFUSED_AS_UNSUPPORTED = "refused: unsupported_recording"


def _outcome(recording: bytes) -> str:
    """What validation makes of a recording, in the form _accepted gives."""
    try:
        audio = validate_recording(recording)
    except SajellyError as refusal:
        return f"refused: {refusal.code}"
    channels, sample_width, rate, seconds = _wav_shape(audio.wav)
    return (
        f"accepted: WAV, {channels} channel, {8 * sample_width}-bit, {rate} Hz, "
        f"{seconds:.1f} s"
    )


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("make_recording", "expected"),
    [
        pytest.param(
            lambda: webm_recording(5.0),
            _accepted(5.0),
            marks=pytest.mark.id("TC-VOICE-005-01"),
            id="TC-VOICE-005-01",
        ),
        pytest.param(
            lambda: matroska_recording(1.0),
            _accepted(1.0),
            marks=pytest.mark.id("TC-VOICE-005-33"),
            id="TC-VOICE-005-33",
        ),
        pytest.param(
            lambda: matroska_recording_with_webm_in_void(1.0),
            _accepted(1.0),
            marks=pytest.mark.id("TC-VOICE-005-34"),
            id="TC-VOICE-005-34",
        ),
        pytest.param(
            # Past the retired 240-second limit, within 2,000,000 bytes.
            lambda: webm_recording(241.0),
            _accepted(241.0),
            marks=pytest.mark.id("TC-VOICE-005-36"),
            id="TC-VOICE-005-36",
        ),
        pytest.param(
            lambda: b"",
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-05"),
            id="TC-VOICE-005-05",
        ),
        pytest.param(
            lambda: b"not a recording" * 100,
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-06"),
            id="TC-VOICE-005-06",
        ),
        pytest.param(
            lambda: wav_recording(1.0),
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-07"),
            id="TC-VOICE-005-07",
        ),
        pytest.param(
            lambda: ogg_recording(1.0),
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-08"),
            id="TC-VOICE-005-08",
        ),
        pytest.param(
            # A WebM with an audio track, but no samples in it.
            lambda: webm_recording(0.0),
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-35"),
            id="TC-VOICE-005-35",
        ),
        pytest.param(
            # A WebM with a video track and no audio track.
            lambda: webm_video_only(1.0),
            REFUSED_AS_UNSUPPORTED,
            marks=pytest.mark.id("TC-VOICE-005-37"),
            id="TC-VOICE-005-37",
        ),
    ],
)
def test_validates_a_recording(
    make_recording: Callable[[], bytes], expected: str
) -> None:
    """Decodable WebM or Matroska audio is accepted whole; the rest is refused."""
    # Given a recording within the size limit
    recording = make_recording()

    # When it is validated
    outcome = _outcome(recording)

    # Then it becomes the model's 16-bit mono 24 kHz WAV of the same length, or it
    # is refused as unsupported
    assert outcome == expected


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
