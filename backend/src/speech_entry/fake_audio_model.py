"""A scripted audio model, for tests and for runs without a provider."""

from collections.abc import Iterable
from typing import Self

from src.speech_entry.audio_model import (
    AudioInput,
    AudioModelError,
    Locale,
    SpokenAudio,
)
from src.speech_entry.sale_model import CustomerDraft, SaleOrderDraft
from src.speech_entry.voice_interaction_model import SaleNoteDraft, TurnAnswer

_SAMPLE_CUSTOMER = CustomerDraft(first_name="طارق", last_name="حسين")
_SAMPLE_PRODUCTS = ["عجانة حلة صغيرة"]
_SAMPLE_SUMMARY = "طارق حسين: عجانة حلة صغيرة بخمستاشر ألف، دفع ٣ آلاف."
_SAMPLE_CORRECTION = "طارق حسين دفع ٤ آلاف من خمستاشر ألف، والباقي حداشر ألف."


def _sample_draft(paid: int) -> SaleNoteDraft:
    return SaleNoteDraft(
        customer=_SAMPLE_CUSTOMER,
        sale_order=SaleOrderDraft(products=_SAMPLE_PRODUCTS, total=15_000, paid=paid),
    )


class FakeAudioModel:
    """Plays back scripted answers and records what it was asked.

    It satisfies AudioModel without calling a provider.

    Attributes:
        requests: Each recording it was asked to interpret, with the note given
            for a correction, or None for a new proposal.
        spoken_texts: Each text it was asked to speak.
        locales: The locale of each call, in the order of the calls.
    """

    requests: list[tuple[AudioInput, SaleNoteDraft | None]]
    spoken_texts: list[str]
    locales: list[Locale]

    def __init__(
        self,
        interpretations: Iterable[TurnAnswer | AudioModelError],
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
        self.spoken_texts = []
        self.locales = []

    @classmethod
    def sample(cls) -> Self:
        """Script one sale and a correction of its payment, for runs without a provider.

        Returns:
            A model that interprets its first recording as one customer's sale
            and its second as a correction of the amount paid.
        """
        return cls(
            [
                TurnAnswer(draft=_sample_draft(paid=3_000), reply=_SAMPLE_SUMMARY),
                TurnAnswer(draft=_sample_draft(paid=4_000), reply=_SAMPLE_CORRECTION),
            ]
        )

    async def propose(self, audio: AudioInput, locale: Locale) -> TurnAnswer:
        """Return the next scripted answer, as AudioModel.propose does.

        Args:
            audio: The recording, kept in requests.
            locale: The locale, kept in locales.

        Returns:
            The next scripted interpretation.

        Raises:
            AudioModelError: If that is what the script holds next.
            RuntimeError: If the script is used up.
        """
        self.requests.append((audio, None))
        self.locales.append(locale)
        return self._next_answer()

    async def correct(
        self, audio: AudioInput, current: SaleNoteDraft | None, locale: Locale
    ) -> TurnAnswer:
        """Return the next scripted answer, as AudioModel.correct does.

        Args:
            audio: The recording, kept in requests.
            current: The note being corrected, kept in requests.
            locale: The locale, kept in locales.

        Returns:
            The next scripted interpretation.

        Raises:
            AudioModelError: If that is what the script holds next.
            RuntimeError: If the script is used up.
        """
        self.requests.append((audio, current))
        self.locales.append(locale)
        return self._next_answer()

    async def speak(self, text: str, locale: Locale) -> SpokenAudio:
        """Return the scripted speech, as AudioModel.speak does.

        Args:
            text: The text, kept in spoken_texts.
            locale: The locale, kept in locales.

        Returns:
            The scripted audio.

        Raises:
            AudioModelError: If the script holds an error for speech.
        """
        self.spoken_texts.append(text)
        self.locales.append(locale)
        if isinstance(self._speech, AudioModelError):
            raise self._speech
        return self._speech

    def _next_answer(self) -> TurnAnswer:
        answer = next(self._script, None)
        if answer is None:
            raise RuntimeError("The scripted answers are used up.")
        if isinstance(answer, AudioModelError):
            raise answer
        return answer
