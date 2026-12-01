"""The audio model, backed by OpenAI."""

from src.speech_entry.audio_model import (
    AudioInput,
    AudioModelSettings,
    Interpretation,
    Locale,
    Note,
    SpokenAudio,
)

DEFAULT_MODEL = "gpt-audio-1.5"
DEFAULT_VOICE = "coral"


class OpenAIAudioModel:
    """Understands and speaks through OpenAI's audio model.

    It satisfies AudioModel. A recording is interpreted through an update_note
    function call that carries the whole note. The function's arguments are
    validated here, because the model offers no strict structured output.
    """

    def __init__(self, settings: AudioModelSettings) -> None:
        """Prepare a model that calls OpenAI.

        Args:
            settings: The API key, and the model and voice to use. An empty model
                means DEFAULT_MODEL; an empty voice means DEFAULT_VOICE.
        """
        raise NotImplementedError

    async def propose(self, audio: AudioInput, locale: Locale) -> Interpretation:
        """Interpret a new recording, as AudioModel.propose promises."""
        raise NotImplementedError

    async def correct(
        self, audio: AudioInput, current: Note, locale: Locale
    ) -> Interpretation:
        """Interpret a spoken correction, as AudioModel.correct promises."""
        raise NotImplementedError

    async def speak(self, text: str, locale: Locale) -> SpokenAudio:
        """Speak the text, as AudioModel.speak promises."""
        raise NotImplementedError
