"""Checks a submitted recording against the limits and decodes it."""

from dataclasses import dataclass

from src.speech_entry.audio_model import AudioInput

MAX_RECORDING_BYTES = 25_000_000
MAX_RECORDING_SECONDS = 240


@dataclass(eq=False)
class RecordingTooLarge(Exception):
    """The recording is larger than MAX_RECORDING_BYTES.

    Attributes:
        size_bytes: The recording's size in bytes.
    """

    size_bytes: int


class UnsupportedRecording(Exception):
    """The recording is not decodable WebM audio, or it is empty."""


@dataclass(eq=False)
class RecordingTooLong(Exception):
    """The decoded recording is longer than MAX_RECORDING_SECONDS.

    Attributes:
        duration_seconds: The decoded recording's length in seconds.
    """

    duration_seconds: float


def validate_recording(recording: bytes) -> AudioInput:
    """Check a recording against the limits and decode it to WAV.

    Args:
        recording: The submitted bytes, expected to be WebM audio.

    Returns:
        The decoded audio.

    Raises:
        RecordingTooLarge: If it is larger than MAX_RECORDING_BYTES.
        UnsupportedRecording: If it is not decodable WebM audio, or it is empty.
        RecordingTooLong: If the decoded audio is longer than MAX_RECORDING_SECONDS.
    """
    raise NotImplementedError
