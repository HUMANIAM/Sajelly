"""Checks a submitted recording against the limits and decodes it."""

from src.speech_entry.audio_model import AudioInput

MAX_RECORDING_BYTES = 25_000_000
MAX_RECORDING_SECONDS = 240


def validate_recording(recording: bytes) -> AudioInput:
    """Check a recording against the limits and decode it to WAV.

    Args:
        recording: The submitted bytes, expected to be WebM audio.

    Returns:
        The decoded audio.

    Raises:
        RecordingTooLarge: If it is larger than 25,000,000 bytes.
        UnsupportedRecording: If it is not decodable WebM audio, or it is empty.
        RecordingTooLong: If the decoded audio is longer than 240 seconds.
    """
    raise NotImplementedError
