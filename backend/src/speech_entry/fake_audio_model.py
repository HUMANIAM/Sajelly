"""A scripted audio model, for tests and for runs without a provider."""

from collections.abc import Iterable
from dataclasses import replace
from typing import Self

from src.speech_entry.audio_model import (
    AudioInput,
    AudioModelError,
    Interpretation,
    SpokenAudio,
)
from src.speech_entry.proposal import Note

# The worked example: طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and
# paid 3,000 EGP; the user then corrects the payment to 4,000 EGP.
_SAMPLE_NOTE = Note(
    customer_name="طارق حسين",
    products=("عجانة حلة صغيرة",),
    total=15_000,
    paid=3_000,
)
_SAMPLE_SUMMARY = "طارق حسين: عجانة حلة صغيرة بخمستاشر ألف، دفع ٣ آلاف."
_SAMPLE_CORRECTION = "طارق حسين دفع ٤ آلاف من خمستاشر ألف، والباقي حداشر ألف."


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
        self._script = iter(list(interpretations))
        self._speech = SpokenAudio(b"") if speech is None else speech
        self.requests = []
        self.spoken = []

    @classmethod
    def sample(cls) -> Self:
        """Script the worked example, for runs without a provider.

        Returns:
            A model that understands the Tarek Hussein note first, then the
            correction of the payment to 4,000 EGP.
        """
        return cls(
            [
                Interpretation(_SAMPLE_NOTE, _SAMPLE_SUMMARY),
                Interpretation(replace(_SAMPLE_NOTE, paid=4_000), _SAMPLE_CORRECTION),
            ]
        )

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
        self.requests.append((audio, None))
        return self._next_answer()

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
        self.requests.append((audio, current))
        return self._next_answer()

    async def speak(self, text: str) -> SpokenAudio:
        """Return the scripted speech, as AudioModel.speak does.

        Args:
            text: The text, kept in spoken.

        Returns:
            The scripted audio.

        Raises:
            AudioModelError: If the script holds an error for speech.
        """
        self.spoken.append(text)
        if isinstance(self._speech, AudioModelError):
            raise self._speech
        return self._speech

    def _next_answer(self) -> Interpretation:
        answer = next(self._script, None)
        if answer is None:
            raise RuntimeError("The scripted answers are used up.")
        if isinstance(answer, AudioModelError):
            raise answer
        return answer
