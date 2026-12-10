"""Verify the service and real media decoder working together."""

import io
import wave

import pytest
from src.speech_entry import service
from src.speech_entry.service import RecordingTooLong, validate_recording

from sajelly_testing_helpers.recordings import (
    Format,
    an_audio_record,
    captured_duration,
)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.parametrize(
    ("format", "duration"),
    [
        pytest.param(
            "WebM",
            180.0,
            marks=pytest.mark.id("TC-VOICE-005-001"),
            id="TC-VOICE-005-001",
        ),
        pytest.param(
            "Matroska",
            0.1,
            marks=pytest.mark.id("TC-VOICE-005-002"),
            id="TC-VOICE-005-002",
        ),
    ],
)
def test_accepts_supported_recording(format: Format, duration: float) -> None:
    # Given real supported audio within the production size and duration limits
    recording = an_audio_record(format=format, duration=duration)
    assert 0 < len(recording) <= service.MAX_RECORDING_BYTES
    assert captured_duration(recording) == duration

    # When the service validates the recording using real media
    audio = validate_recording(recording)

    # Then the model receives the complete recording in its required WAV format
    with wave.open(io.BytesIO(audio.wav), "rb") as wav:
        assert wav.getnchannels() == 1
        assert wav.getsampwidth() == 2
        assert wav.getframerate() == 24_000
        assert wav.getnframes() == round(duration * 24_000)


@pytest.mark.requirement("VOICE-005")
@pytest.mark.id("TC-VOICE-005-023")
def test_rejects_real_recording_exceeding_production_duration() -> None:
    # Given valid-sized WebM audio exceeding the production duration limit
    duration = 180.1
    recording = an_audio_record(duration=duration)
    assert 0 < len(recording) <= service.MAX_RECORDING_BYTES
    assert captured_duration(recording) == duration

    # When the service validates the recording
    with pytest.raises(RecordingTooLong) as rejection:
        validate_recording(recording)

    # Then the service rejects it with the three-minute limit
    assert rejection.value.code == "recording_too_long"
    assert rejection.value.limit_minutes == 3
