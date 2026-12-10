"""Verify the voice interaction service's recording acceptance contract."""

from unittest.mock import Mock

import pytest
from src.speech_entry import service
from src.speech_entry.audio_decoder import (
    Container,
    DecodedDurationExceeded,
    DecodedRecording,
    UndecodableRecording,
)
from src.speech_entry.audio_model import MODEL_AUDIO_FORMAT, AudioInput
from src.speech_entry.errors import SajellyError
from src.speech_entry.service import (
    EmptyRecording,
    RecordingTooLarge,
    RecordingTooLong,
    UnsupportedRecording,
    validate_recording,
)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "recording",
    [
        pytest.param(
            b"abc",  # One byte below the encoded size limit
            marks=pytest.mark.id("TC-VOICE-005-002"),
            id="TC-VOICE-005-002",
        ),
        pytest.param(
            b"abcd",  # Exactly at the encoded size limit
            marks=pytest.mark.id("TC-VOICE-005-001"),
            id="TC-VOICE-005-001",
        ),
    ],
)
def test_accepts_recording_within_encoded_size_limit(
    recording: bytes, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Given decodable supported audio below or at the encoded size limit
    maximum_supported_recording_size = 4
    maximum_supported_recording_duration = 0.1
    monkeypatch.setattr(
        service, "MAX_RECORDING_BYTES", maximum_supported_recording_size
    )
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )
    decoded = DecodedRecording(Container.MATROSKA, b"decoded audio")

    decode = Mock(return_value=decoded)
    monkeypatch.setattr(service, "decode_to", decode)

    # When the service validates the recording
    audio = validate_recording(recording)

    # Then it requests the model's format within the configured duration limit
    decode.assert_called_once_with(
        recording, MODEL_AUDIO_FORMAT, maximum_supported_recording_duration
    )
    # And returns exactly the decoded audio for the model
    assert audio == AudioInput(wav=decoded.audio)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-011")
def test_rejects_recording_above_maximum_supported_size(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given a recording one byte larger than the encoded size limit
    maximum_supported_recording_size = 4
    recording = b"abcde"
    monkeypatch.setattr(
        service, "MAX_RECORDING_BYTES", maximum_supported_recording_size
    )

    decode = Mock()
    monkeypatch.setattr(service, "decode_to", decode)

    # When the service validates the recording
    with pytest.raises(RecordingTooLarge) as rejection:
        validate_recording(recording)

    # Then the recording is rejected before decoding
    assert rejection.value.code == "recording_too_large"
    decode.assert_not_called()


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-010")
def test_rejects_empty_recording(monkeypatch: pytest.MonkeyPatch) -> None:
    # Given a recording with no encoded bytes
    recording = b""
    decode = Mock()
    monkeypatch.setattr(service, "decode_to", decode)

    # When the service validates the recording
    with pytest.raises(EmptyRecording) as rejection:
        validate_recording(recording)

    # Then the recording is rejected as empty before decoding
    assert rejection.value.code == "empty_recording"
    decode.assert_not_called()


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-009")
def test_production_maximum_supported_recording_size() -> None:
    # Given the production recording policy
    # When reading its encoded size limit
    maximum_supported_recording_size = service.MAX_RECORDING_BYTES

    # Then the limit is 2 MB
    assert maximum_supported_recording_size == 2_000_000


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-014")
def test_production_maximum_supported_recording_duration() -> None:
    # Given the production recording policy
    # When reading its captured duration limit
    maximum_supported_recording_duration = service.MAX_RECORDING_SECONDS

    # Then the limit is three minutes
    assert maximum_supported_recording_duration == 180


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    "container",
    [
        pytest.param(
            Container.WAV,
            marks=pytest.mark.id("TC-VOICE-005-005"),
            id="TC-VOICE-005-005",
        ),
        pytest.param(
            Container.OGG,
            marks=pytest.mark.id("TC-VOICE-005-006"),
            id="TC-VOICE-005-006",
        ),
        pytest.param(
            Container.OTHER,
            marks=pytest.mark.id("TC-VOICE-005-007"),
            id="TC-VOICE-005-007",
        ),
    ],
)
def test_rejects_unsupported_recording_container(
    container: Container, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Given valid-sized audio decoded from an unsupported container
    recording = b"recording"
    decoded = DecodedRecording(container, b"decoded audio")
    monkeypatch.setattr(service, "decode_to", Mock(return_value=decoded))

    # When the service validates the recording
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)

    # Then the service rejects the unsupported container
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-018")
def test_rejects_undecodable_recording(monkeypatch: pytest.MonkeyPatch) -> None:
    # Given a valid-sized recording whose audio cannot be decoded
    recording = b"recording"
    assert 0 < len(recording) <= service.MAX_RECORDING_BYTES
    monkeypatch.setattr(service, "decode_to", Mock(side_effect=UndecodableRecording))

    # When the service validates the recording
    with pytest.raises(UnsupportedRecording) as rejection:
        validate_recording(recording)

    # Then decoding failure becomes an unsupported recording rejection
    assert rejection.value.code == "unsupported_recording"


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-015")
def test_rejects_recording_exceeding_supported_duration(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given a valid-sized recording whose decoded audio exceeds the duration limit
    recording = b"recording"
    maximum_supported_recording_duration = 60
    monkeypatch.setattr(
        service, "MAX_RECORDING_SECONDS", maximum_supported_recording_duration
    )

    monkeypatch.setattr(service, "decode_to", Mock(side_effect=DecodedDurationExceeded))

    # When the service validates the recording
    with pytest.raises(RecordingTooLong) as rejection:
        validate_recording(recording)

    # Then the service rejects it and reports the permitted duration in minutes
    assert rejection.value.code == "recording_too_long"
    assert rejection.value.limit_minutes == 1


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("rejection", "explanation"),
    [
        pytest.param(
            UnsupportedRecording(),
            "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
            marks=pytest.mark.id("TC-VOICE-005-008"),
            id="TC-VOICE-005-008",
        ),
        pytest.param(
            EmptyRecording(),
            "التسجيل فاضي. سجّل تاني من التطبيق.",
            marks=pytest.mark.id("TC-VOICE-005-012"),
            id="TC-VOICE-005-012",
        ),
        pytest.param(
            RecordingTooLarge(size_mb=2.5),
            "حجم التسجيل ٢٫٥ ميجا، والحد ٢ ميجا. سجّل تاني وخليه أقصر.",  # noqa: RUF001
            marks=pytest.mark.id("TC-VOICE-005-013"),
            id="TC-VOICE-005-013",
        ),
        pytest.param(
            RecordingTooLong(limit_minutes=3.0),
            "التسجيل أطول من ٣ دقايق. سجّل تاني وخليه أقصر.",
            marks=pytest.mark.id("TC-VOICE-005-016"),
            id="TC-VOICE-005-016",
        ),
    ],
)
def test_explains_recording_rejection(
    rejection: SajellyError, explanation: str
) -> None:
    # Given a product rejection with an expected Egyptian Arabic explanation
    # When the rejection is explained in Egyptian Arabic
    explained = rejection.describe("ar-EG")

    # Then the user receives the expected reason and recovery instruction
    assert explained == explanation
