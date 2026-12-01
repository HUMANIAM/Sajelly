"""Checks a submitted recording against the limits and decodes it."""

from dataclasses import dataclass
from typing import ClassVar

from src.speech_entry.audio_model import AudioInput

MAX_RECORDING_BYTES = 25_000_000
MAX_RECORDING_SECONDS = 240


@dataclass(eq=False)
class RecordingTooLarge(Exception):
    """The recording is larger than MAX_RECORDING_BYTES.

    Attributes:
        size_bytes: The recording's size in bytes.
    """

    code: ClassVar[str] = "recording_too_large"
    size_bytes: int

    @property
    def context(self) -> dict[str, int | float]:
        """The recording's size_bytes and the limit_bytes, MAX_RECORDING_BYTES."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            The recording's size and the limit, in megabytes, and to record a
            shorter one.
        """
        raise NotImplementedError


class UnsupportedRecording(Exception):
    """The recording is not decodable WebM audio, or it is empty."""

    code: ClassVar[str] = "unsupported_recording"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the recording could not be heard, and to record again from the
            app.
        """
        raise NotImplementedError


@dataclass(eq=False)
class RecordingTooLong(Exception):
    """The decoded recording is longer than MAX_RECORDING_SECONDS.

    Attributes:
        duration_seconds: The decoded recording's length in seconds.
    """

    code: ClassVar[str] = "recording_too_long"
    duration_seconds: float

    @property
    def context(self) -> dict[str, int | float]:
        """The duration_seconds and the limit_seconds, MAX_RECORDING_SECONDS."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            The recording's length and the limit, in minutes and seconds, and to
            record a shorter one.
        """
        raise NotImplementedError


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
