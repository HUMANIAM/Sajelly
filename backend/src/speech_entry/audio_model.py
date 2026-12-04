"""The audio model: understands spoken customer notes and speaks text."""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar, Protocol

from src.speech_entry.errors import SajellyError
from src.speech_entry.media import AudioInput, SpokenAudio
from src.speech_entry.voice_interaction_model import Locale, SaleNoteDraft, TurnAnswer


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


@dataclass(eq=False)
class AudioModelError(SajellyError):
    """The model was unreachable, returned an error, or replied unusably."""

    code: ClassVar[str] = "audio_model_failed"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": (
            "حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة."
            " جرّب تاني بعد شوية."
        ),
    }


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
            a question about a detail the model still needs. When it
            understands no sale, the draft is None and the reply, in the
            locale's language, says what it could not understand and which
            details a sale requires from the user.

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
            correction while the reply asks about another detail. When it still
            understands no sale, the draft is None and the reply says what is
            missing, as for propose.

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
