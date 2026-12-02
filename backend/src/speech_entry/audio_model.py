"""The audio model: understands spoken customer notes and speaks text."""

from dataclasses import dataclass
from typing import ClassVar, Protocol

from src.speech_entry.voice_interaction_model import SaleNoteDraft, TurnAnswer


@dataclass(frozen=True)
class AudioInput:
    """WAV audio with signed 16-bit PCM encoding, mono, at 24 kHz."""

    wav: bytes


@dataclass(frozen=True)
class Locale:
    """The language a note is spoken in and the currency its amounts are in.

    Attributes:
        language: A BCP 47 language tag, such as "ar-EG".
        currency: An ISO 4217 currency code, such as "EGP".
    """

    language: str
    currency: str


@dataclass(frozen=True)
class SpokenAudio:
    """Speech encoded as MP3."""

    mp3: bytes


@dataclass(frozen=True)
class AudioModelSettings:
    """How an audio model reaches the provider behind it.

    Attributes:
        api_key: The key that authorizes calls to the provider.
        model: The provider's model name; empty for the audio model's default.
        voice: The voice the model speaks with; empty for the audio model's default.
    """

    api_key: str
    model: str = ""
    voice: str = ""


class AudioModelError(Exception):
    """The model was unreachable, returned an error, or replied unusably."""

    code: ClassVar[str] = "audio_model_failed"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the model could not understand the recording, that the note
            did not change, and to try again later.
        """
        raise NotImplementedError


class AudioModel(Protocol):
    """Understands a spoken customer note, and speaks text, in a given locale.

    It cannot save anything, and it sees only the draft it is given. It answers
    in the shape of TurnAnswer, the model a voice turn keeps.
    """

    async def propose(self, audio: AudioInput, locale: Locale) -> TurnAnswer:
        """Interpret a spoken description of a customer's transaction.

        Args:
            audio: Spoken customer and transaction information.
            locale: The language it is spoken in and the currency of its amounts.

        Returns:
            The whole draft as understood, and the reply. A draft can accompany
            a question about a detail the model still needs.

        Raises:
            AudioModelError: If a valid reply cannot be produced.
        """

    async def correct(
        self, audio: AudioInput, current: SaleNoteDraft | None, locale: Locale
    ) -> TurnAnswer:
        """Interpret a spoken correction to the draft under review.

        Args:
            audio: Spoken correction.
            current: The draft the correction refers to, or None if there is none.
            locale: The correction's language and the draft's currency.

        Returns:
            The whole updated draft and the reply. The draft can include a clear
            correction while the reply asks about another detail.

        Raises:
            AudioModelError: If a valid reply cannot be produced.
        """

    async def speak(self, text: str, locale: Locale) -> SpokenAudio:
        """Generate spoken audio from the supplied text.

        Args:
            text: Content to be spoken.
            locale: The language to speak it in.

        Returns:
            Audio representing the supplied text.

        Raises:
            AudioModelError: If usable audio cannot be produced.
        """
