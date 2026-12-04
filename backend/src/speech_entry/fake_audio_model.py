"""A scripted audio model, for tests and for runs without a provider."""

from collections.abc import Iterable
from typing import Self

from src.speech_entry.audio_model import AudioModelError, Interpretation
from src.speech_entry.media import AudioInput, SpokenAudio
from src.speech_entry.proposal import Note


class FakeAudioModel:
    """Plays back scripted answers and records what it was asked.

    It satisfies AudioModel without calling a provider.

    Attributes:
        requests: Each recording it was asked to interpret, with the note given
            for a correction, or None for a new proposal.
        spoken: Each text it was asked to speak.
    """

    requests: list[tuple[AudioInput, Note | None]]
    spoken: list[str]

    def __init__(
        self,
        interpretations: Iterable[Interpretation | AudioModelError],
        speech: SpokenAudio | AudioModelError | None = None,
    ) -> None:
        """Script the model's answers.

        Args:
            interpretations: What each propose or correct call returns, in order.
                An AudioModelError in the script is raised instead of returned.
            speech: What every speak call returns, or raises if it is an
                AudioModelError. None gives empty audio.
        """
        raise NotImplementedError

    @classmethod
    def sample(cls) -> Self:
        """Script the worked example, for runs without a provider.

        Returns:
            A model that understands the Tarek Hussein note first, then the
            correction of the payment to 4,000 EGP.
        """
        raise NotImplementedError

    async def propose(self, audio: AudioInput) -> Interpretation:
        """Return the next scripted answer, as AudioModel.propose does.

        Args:
            audio: The recording, kept in requests.

        Returns:
            The next scripted interpretation.

        Raises:
            AudioModelError: If that is what the script holds next.
            RuntimeError: If the script is used up.
        """
        raise NotImplementedError

    async def correct(self, audio: AudioInput, current: Note) -> Interpretation:
        """Return the next scripted answer, as AudioModel.correct does.

        Args:
            audio: The recording, kept in requests.
            current: The note being corrected, kept in requests.

        Returns:
            The next scripted interpretation.

        Raises:
            AudioModelError: If that is what the script holds next.
            RuntimeError: If the script is used up.
        """
        raise NotImplementedError

    async def speak(self, text: str) -> SpokenAudio:
        """Return the scripted speech, as AudioModel.speak does.

        Args:
            text: The text, kept in spoken.

        Returns:
            The scripted audio.

        Raises:
            AudioModelError: If the script holds an error for speech.
        """
        raise NotImplementedError
