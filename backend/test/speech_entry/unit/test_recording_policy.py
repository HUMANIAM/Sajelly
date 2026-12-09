"""Verify VOICE-005's recording rules: which recordings Sajelly accepts.

Each test varies one property of a recording, its format, size, duration or
audio, and keeps the others valid, as VOICE-005's acceptance criteria do.
"""

import pytest
from src.speech_entry.errors import SajellyError
from src.speech_entry.service import (
    EmptyRecording,
    RecordingTooLarge,
    RecordingTooLong,
    UnsupportedRecording,
    validate_recording,
)

from sajelly_testing_helpers.recordings import (
    Audio,
    Format,
    a_recording,
    captured_duration,
)

# The outcomes VOICE-005 gives, as _outcome writes them.
ACCEPTED = "accepted"
UNSUPPORTED = "rejected: unsupported_recording"
EMPTY = "rejected: empty_recording"
TOO_LARGE = "rejected: recording_too_large (size_mb=2.1, limit_mb=2.0)"
TOO_LONG = "rejected: recording_too_long (limit_seconds=180)"


def _outcome(recording: bytes) -> str:
    """What Sajelly makes of a recording: accepted, or rejected with its reason."""
    try:
        validate_recording(recording)
    except SajellyError as rejection:
        context = rejection.context.items()
        values = ", ".join(f"{name}={value}" for name, value in context)
        return f"rejected: {rejection.code}" + (f" ({values})" if values else "")
    return ACCEPTED


# What a row varies: format, size, duration, audio, or a rejection to explain.
Varied = str | int | float | SajellyError


def _case(test_id: str, value: Varied, expected: str) -> object:
    """One row of a table: a test ID, the value it varies and what to expect."""
    return pytest.param(value, expected, marks=pytest.mark.id(test_id), id=test_id)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("format", "expected"),
    [
        _case("TC-VOICE-005-001", "WebM", ACCEPTED),
        _case("TC-VOICE-005-002", "Matroska", ACCEPTED),
        _case("TC-VOICE-005-003", "WAV", UNSUPPORTED),
        _case("TC-VOICE-005-004", "Ogg", UNSUPPORTED),
    ],
)
def test_format(format: Format, expected: str) -> None:
    """A supported format is accepted; an unsupported one is rejected."""
    # Given a decodable recording within the size limit, in the format
    recording = a_recording(format=format)

    # When Sajelly validates it
    outcome = _outcome(recording)

    # Then it is accepted, or rejected as unsupported
    assert outcome == expected


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("size", "expected"),
    [
        _case("TC-VOICE-005-006", 2_000_000, ACCEPTED),
        _case("TC-VOICE-005-007", 0, EMPTY),
        _case("TC-VOICE-005-008", 2_000_001, TOO_LARGE),
    ],
)
def test_size(size: int, expected: str) -> None:
    """A size up to 2,000,000 bytes is accepted; none, or more, is rejected."""
    # Given a decodable WebM recording of the size in bytes
    recording = a_recording(size=size)

    # When Sajelly validates it
    outcome = _outcome(recording)

    # Then it is accepted, or rejected for its size
    assert outcome == expected


# The smallest duration step at the agreed 24 kHz measurement resolution.
DURATION_STEP_SECONDS = 1 / 24_000


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("duration", "expected"),
    [
        _case("TC-VOICE-005-018", 180 - DURATION_STEP_SECONDS, ACCEPTED),
        _case("TC-VOICE-005-015", 180, ACCEPTED),
        _case("TC-VOICE-005-019", 180 + DURATION_STEP_SECONDS, TOO_LONG),
        _case("TC-VOICE-005-016", 181, TOO_LONG),
    ],
)
def test_duration(duration: float, expected: str) -> None:
    """Recordings up to 180 seconds are accepted; longer ones are refused."""
    # Given a decodable WebM recording of the duration, within the size limit
    recording = a_recording(duration=duration)
    assert 0 < len(recording) <= 2_000_000
    assert captured_duration(recording) == duration

    # When Sajelly validates it
    outcome = _outcome(recording)

    # Then it is accepted or rejected for its duration
    assert outcome == expected


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("audio", "expected"),
    [
        _case("TC-VOICE-005-011", "sound", ACCEPTED),
        _case("TC-VOICE-005-012", "cut off", UNSUPPORTED),
        _case("TC-VOICE-005-013", "no samples", UNSUPPORTED),
        _case("TC-VOICE-005-014", "no audio track", UNSUPPORTED),
    ],
)
def test_audio(audio: Audio, expected: str) -> None:
    """Audio that decodes is accepted; audio that does not is rejected."""
    # Given a WebM recording within the size limit, with the audio
    recording = a_recording(audio=audio)

    # When Sajelly validates it
    outcome = _outcome(recording)

    # Then it is accepted, or rejected as unsupported
    assert outcome == expected


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("rejection", "explanation"),
    [
        _case(
            "TC-VOICE-005-005",
            UnsupportedRecording(),
            "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
        ),
        _case(
            "TC-VOICE-005-009",
            EmptyRecording(),
            "التسجيل فاضي. سجّل تاني من التطبيق.",
        ),
        _case(
            "TC-VOICE-005-017",
            RecordingTooLong(limit_seconds=180),
            "التسجيل أطول من ١٨٠ ثانية. سجّل تاني وخليه أقصر.",
        ),
        _case(
            "TC-VOICE-005-010",
            RecordingTooLarge(size_mb=2.5),
            "حجم التسجيل ٢٫٥ ميجا، والحد ٢ ميجا. سجّل تاني وخليه أقصر.",  # noqa: RUF001
        ),
    ],
)
def test_explains_a_rejection(rejection: SajellyError, explanation: str) -> None:
    """A rejected recording is explained, with what to do next."""
    # Given a rejected recording
    # When the rejection is explained in Egyptian Arabic
    explained = rejection.describe("ar-EG")

    # Then it says what went wrong and what to do next
    assert explained == explanation
