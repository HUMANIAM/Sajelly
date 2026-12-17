"""The audio model: understands spoken customer notes and speaks text."""

from dataclasses import dataclass
from typing import Protocol

from src.speech_entry.audio_decoder import DecodeFormat, DecodeTarget
from src.speech_entry.proposal import Note

# The WAV the model hears.
MODEL_AUDIO_FORMAT = DecodeTarget(
    format=DecodeFormat.WAV_PCM16, channels=1, sample_rate=24_000
)


@dataclass(frozen=True)
class AudioInput:
    """Speech as the model hears it: WAV in MODEL_AUDIO_FORMAT."""

    wav: bytes


@dataclass(frozen=True)
class SpokenAudio:
    """Speech the model speaks, encoded as MP3."""

    mp3: bytes


@dataclass(frozen=True)
class Interpretation:
    """What the model understood from one recording.

    Attributes:
        note: The whole note, or None when the model asks a question instead.
        summary: A short summary of the note, or the question, in Egyptian Arabic.
    """

    note: Note | None
    summary: str


class AudioModelError(Exception):
    """The model was unreachable, returned an error, or replied unusably."""


class AudioModel(Protocol):
    """Understands a customer note spoken in Egyptian Arabic, and speaks text.

    It cannot save anything, and it sees only the note it is given.
    """

    async def propose(self, audio: AudioInput) -> Interpretation:
        """Interpret a spoken description of a customer's transaction.

        Args:
            audio: Spoken customer and transaction information.

        Returns:
            The whole note the user described, or a clarification question.

        Raises:
            AudioModelError: If a valid reply cannot be produced.
        """

    async def correct(self, audio: AudioInput, current: Note) -> Interpretation:
        """Interpret a spoken correction to an existing note.

        Args:
            audio: Spoken correction.
            current: Note to which the correction refers.

        Returns:
            The whole corrected note, or a clarification question.

        Raises:
            AudioModelError: If a valid reply cannot be produced.
        """

    async def speak(self, text: str) -> SpokenAudio:
        """Generate spoken audio from the supplied text.

        Args:
            text: Content to be spoken.

        Returns:
            Audio representing the supplied text.

        Raises:
            AudioModelError: If usable audio cannot be produced.
        """
