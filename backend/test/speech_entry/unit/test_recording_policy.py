"""Verify the recording constraints and rejection explanations of VOICE-005."""

from unittest.mock import patch

import pytest
from src.speech_entry import service
from src.speech_entry.errors import SajellyError
from src.speech_entry.service import (
    EmptyRecording,
    RecordingTooLarge,
    RecordingTooLong,
    UnsupportedRecording,
    validate_recording,
)

from sajelly_testing_helpers.recordings import (
    Format,
    a_video_record,
    an_audio_record,
    captured_duration,
)

# One sample at the normalized audio measurement resolution.
DURATION_STEP_SECONDS = 1 / 24_000


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "format",
    [
        pytest.param(
            "WebM",
            marks=pytest.mark.id("TC-VOICE-005-001"),
            id="TC-VOICE-005-001",
        ),
        pytest.param(
            "Matroska",
            marks=pytest.mark.id("TC-VOICE-005-002"),
            id="TC-VOICE-005-002",
        ),
    ],
)
def test_accepts_supported_recording_format(format: Format) -> None:
    # Given
    recording = an_audio_record(format=format)

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "format",
    [
        pytest.param(
            "WAV",
            marks=pytest.mark.id("TC-VOICE-005-003"),
            id="TC-VOICE-005-003",
        ),
        pytest.param(
            "Ogg",
            marks=pytest.mark.id("TC-VOICE-005-004"),
            id="TC-VOICE-005-004",
        ),
    ],
)
def test_rejects_unsupported_recording_format(format: Format) -> None:
    # Given
    recording = an_audio_record(format=format)

    # When / Then
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-020")
def test_accepts_recording_below_maximum_supported_size(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    recording = an_audio_record()
    maximum_supported_recording_size = len(recording) + 1
    monkeypatch.setattr(
        service, "MAX_RECORDING_BYTES", maximum_supported_recording_size
    )

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-006")
def test_accepts_recording_at_maximum_supported_size(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    recording = an_audio_record()
    maximum_supported_recording_size = len(recording)
    monkeypatch.setattr(
        service, "MAX_RECORDING_BYTES", maximum_supported_recording_size
    )

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-008")
def test_rejects_recording_above_maximum_supported_size(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    recording = an_audio_record()
    maximum_supported_recording_size = len(recording) - 1
    monkeypatch.setattr(
        service, "MAX_RECORDING_BYTES", maximum_supported_recording_size
    )

    # When / Then
    with (
        patch.object(service, "decode_to") as decode,
        pytest.raises(RecordingTooLarge) as rejection,
    ):
        validate_recording(recording)
    assert rejection.value.code == "recording_too_large"
    decode.assert_not_called()


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-007")
def test_rejects_empty_recording() -> None:
    # Given
    recording = b""

    # When / Then
    with (
        patch.object(service, "decode_to") as decode,
        pytest.raises(EmptyRecording) as rejection,
    ):
        validate_recording(recording)
    assert rejection.value.code == "empty_recording"
    decode.assert_not_called()


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-021")
def test_production_maximum_supported_recording_size() -> None:
    # Given / When
    maximum_supported_recording_size = service.MAX_RECORDING_BYTES

    # Then
    assert maximum_supported_recording_size == 2_000_000


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-018")
def test_accepts_recording_below_maximum_supported_duration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    recording_duration = 0.1
    maximum_supported_recording_duration = recording_duration + DURATION_STEP_SECONDS
    recording = an_audio_record(duration=recording_duration)
    assert captured_duration(recording) == recording_duration
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-015")
def test_accepts_recording_at_maximum_supported_duration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    maximum_supported_recording_duration = 0.1
    recording = an_audio_record(duration=maximum_supported_recording_duration)
    assert captured_duration(recording) == maximum_supported_recording_duration
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-019")
def test_rejects_recording_one_sample_above_maximum_supported_duration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    recording_duration = 0.1
    maximum_supported_recording_duration = recording_duration - DURATION_STEP_SECONDS
    recording = an_audio_record(duration=recording_duration)
    assert captured_duration(recording) == recording_duration
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )

    # When / Then
    with pytest.raises(RecordingTooLong) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "recording_too_long"
    assert rejection.value.limit_minutes == maximum_supported_recording_duration / 60


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-016")
def test_rejects_recording_above_maximum_supported_duration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given
    maximum_supported_recording_duration = 0.1
    recording = an_audio_record(duration=0.2)
    assert captured_duration(recording) == 0.2
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )

    # When / Then
    with pytest.raises(RecordingTooLong) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "recording_too_long"
    assert rejection.value.limit_minutes == maximum_supported_recording_duration / 60


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-022")
def test_production_maximum_supported_recording_duration() -> None:
    # Given / When
    maximum_supported_recording_duration = service.MAX_RECORDING_SECONDS

    # Then
    assert maximum_supported_recording_duration == 180


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-011")
def test_accepts_recording_with_decodable_audio() -> None:
    # Given
    recording = an_audio_record()

    # When
    audio = validate_recording(recording)

    # Then
    assert audio.wav


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-012")
def test_rejects_recording_cut_off_before_audio() -> None:
    # Given
    recording = an_audio_record()[:64]

    # When / Then
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-013")
def test_rejects_recording_without_audio_samples() -> None:
    # Given
    recording = an_audio_record(duration=0)

    # When / Then
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-014")
def test_rejects_recording_without_audio_track() -> None:
    # Given
    recording = a_video_record(with_audio=False)

    # When / Then
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("rejection", "explanation"),
    [
        pytest.param(
            UnsupportedRecording(),
            "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
            marks=pytest.mark.id("TC-VOICE-005-005"),
            id="TC-VOICE-005-005",
        ),
        pytest.param(
            EmptyRecording(),
            "التسجيل فاضي. سجّل تاني من التطبيق.",
            marks=pytest.mark.id("TC-VOICE-005-009"),
            id="TC-VOICE-005-009",
        ),
        pytest.param(
            RecordingTooLarge(size_mb=2.5),
            "حجم التسجيل ٢٫٥ ميجا، والحد ٢ ميجا. سجّل تاني وخليه أقصر.",  # noqa: RUF001
            marks=pytest.mark.id("TC-VOICE-005-010"),
            id="TC-VOICE-005-010",
        ),
        pytest.param(
            RecordingTooLong(limit_minutes=3.0),
            "التسجيل أطول من ٣ دقايق. سجّل تاني وخليه أقصر.",
            marks=pytest.mark.id("TC-VOICE-005-017"),
            id="TC-VOICE-005-017",
        ),
    ],
)
def test_explains_recording_rejection(
    rejection: SajellyError, explanation: str
) -> None:
    # Given a recording rejection
    # When
    explained = rejection.describe("ar-EG")

    # Then
    assert explained == explanation
