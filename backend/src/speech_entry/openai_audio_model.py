"""The audio model, backed by OpenAI."""

from src.speech_entry.audio_model import (
    AudioInput,
    AudioModelSettings,
    Locale,
    SpokenAudio,
)
from src.speech_entry.voice_interaction_model import SaleNoteDraft, TurnAnswer

DEFAULT_MODEL = "gpt-audio-1.5"
DEFAULT_VOICE = "coral"


class OpenAIAudioModel:
    """Understands and speaks through OpenAI's audio model.

    It satisfies AudioModel. A recording is interpreted through an update_draft
    function call that carries the whole draft. The function's parameters are
    generated from SaleNoteDraft and its arguments validated with it, so the
    data model is the single source of truth; the model offers no strict
    structured output.
    """

    def __init__(self, settings: AudioModelSettings) -> None:
        """Prepare a model that calls OpenAI.

        Args:
            settings: The API key, and the model and voice to use. An empty model
                means DEFAULT_MODEL; an empty voice means DEFAULT_VOICE.
        """
        raise NotImplementedError

    async def propose(self, audio: AudioInput, locale: Locale) -> TurnAnswer:
        """Interpret a new recording, as AudioModel.propose promises."""
        raise NotImplementedError

    async def correct(
        self, audio: AudioInput, current: SaleNoteDraft | None, locale: Locale
    ) -> TurnAnswer:
        """Interpret a spoken correction, as AudioModel.correct promises."""
        raise NotImplementedError

    async def speak(self, text: str, locale: Locale) -> SpokenAudio:
        """Speak the text, as AudioModel.speak promises."""
        raise NotImplementedError
