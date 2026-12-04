"""The audio model, backed by OpenAI's gpt-audio-1.5."""

from src.speech_entry.audio_model import Interpretation
from src.speech_entry.media import AudioInput, SpokenAudio
from src.speech_entry.proposal import Note
from src.speech_entry.settings import AudioModelSettings


class OpenAIAudioModel:
    """Understands and speaks through OpenAI's audio model.

    It satisfies AudioModel. A recording is interpreted through an update_note
    function call that carries the whole note. The function's arguments are
    validated here, because the model offers no strict structured output.
    """

    def __init__(self, settings: AudioModelSettings) -> None:
        """Prepare a model that calls OpenAI.

        Args:
            settings: The model, voice and API key to use.

        Raises:
            AudioModelNotConfigured: If the settings carry no API key.
        """
        raise NotImplementedError

    async def propose(self, audio: AudioInput) -> Interpretation:
        """Interpret a new recording, as AudioModel.propose promises."""
        raise NotImplementedError

    async def correct(self, audio: AudioInput, current: Note) -> Interpretation:
        """Interpret a spoken correction, as AudioModel.correct promises."""
        raise NotImplementedError

    async def speak(self, text: str) -> SpokenAudio:
        """Speak the text, as AudioModel.speak promises."""
        raise NotImplementedError
