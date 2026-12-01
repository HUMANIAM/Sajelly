"""The audio model: understands spoken customer notes and speaks text."""

from dataclasses import dataclass
from typing import ClassVar, Protocol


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
class Note:
    """One customer's purchase as understood by the model, in whole currency units.

    Attributes:
        customer_name: The customer's name as spoken, or None if not given.
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        stated_remaining: The remaining amount the user stated, or None.
    """

    customer_name: str | None = None
    products: tuple[str, ...] = ()
    total: int | None = None
    paid: int | None = None
    stated_remaining: int | None = None


@dataclass(frozen=True)
class Interpretation:
    """What the model understood from one recording.

    Attributes:
        note: The whole note as currently understood, including any clear updates.
            None means the model has no note to propose.
        summary: The model's reply in the note's language. It can summarize the
            note and ask for clarification about details that are still unclear.
    """

    note: Note | None
    summary: str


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

    It cannot save anything, and it sees only the note it is given.
    """

    async def propose(self, audio: AudioInput, locale: Locale) -> Interpretation:
        """Interpret a spoken description of a customer's transaction.

        Args:
            audio: Spoken customer and transaction information.
            locale: The language it is spoken in and the currency of its amounts.

        Returns:
            The interpretation and reply. A note can accompany a question about
            a detail the model still needs.

        Raises:
            AudioModelError: If a valid reply cannot be produced.
        """

    async def correct(
        self, audio: AudioInput, current: Note, locale: Locale
    ) -> Interpretation:
        """Interpret a spoken correction to an existing note.

        Args:
            audio: Spoken correction.
            current: Note to which the correction refers.
            locale: The note's language and currency.

        Returns:
            The interpretation and reply. The whole updated note can include a
            clear correction while the reply asks about another detail.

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
