"""A scripted audio model, for running the backend without a provider."""

from collections.abc import Callable
from dataclasses import dataclass

from src.speech_entry.audio_model import AudioModelError
from src.speech_entry.media import AudioInput, SpokenAudio
from src.speech_entry.voice_interaction_model import Locale, SaleNoteDraft, TurnAnswer


@dataclass(frozen=True)
class ModelRequest:
    """One recording the audio model was asked to interpret.

    Attributes:
        audio: The recording, as the model receives it.
        draft: The draft a correction applies to, or None for a first recording.
        locale: The recording's language and the currency of its amounts.
    """

    audio: AudioInput
    draft: SaleNoteDraft | None
    locale: Locale


class StubAudioModel:
    """Satisfies AudioModel from a script, without a provider.

    It starts with no answers: whoever runs the backend with it, such as a
    test, scripts what it answers and reads what it was asked.

    Attributes:
        answers: What each propose or correct call returns, in order. An
            AudioModelError is raised instead of returned.
        speech: What every speak call returns, or raises if it is an
            AudioModelError.
        requests: Each recording it was asked to interpret, in order.
        spoken_texts: Each text it was asked to speak, in order.
        while_answering: Called after a recording arrives and before its answer
            is given, as when the user cancels while the model works.
    """

    def __init__(self) -> None:
        """Start with no answers, silent speech and nothing asked."""
        self.answers: list[TurnAnswer | AudioModelError] = []
        self.speech: SpokenAudio | AudioModelError = SpokenAudio(mp3=b"ID3")
        self.requests: list[ModelRequest] = []
        self.spoken_texts: list[str] = []
        self.while_answering: Callable[[], None] | None = None

    async def propose(self, audio: AudioInput, locale: Locale) -> TurnAnswer:
        """Answer a first recording from the script, as AudioModel.propose does.

        Args:
            audio: The recording, kept in requests.
            locale: Its locale, kept in requests.

        Returns:
            The next scripted answer.

        Raises:
            AudioModelError: If that is what the script holds next.
            AssertionError: If no answer is scripted.
        """
        return self._answer(ModelRequest(audio, None, locale))

    async def correct(
        self, audio: AudioInput, current: SaleNoteDraft | None, locale: Locale
    ) -> TurnAnswer:
        """Answer a correction from the script, as AudioModel.correct does.

        Args:
            audio: The recording, kept in requests.
            current: The draft the correction applies to, kept in requests.
            locale: Its locale, kept in requests.

        Returns:
            The next scripted answer.

        Raises:
            AudioModelError: If that is what the script holds next.
            AssertionError: If no answer is scripted.
        """
        return self._answer(ModelRequest(audio, current, locale))

    async def speak(self, text: str) -> SpokenAudio:
        """Speak from the script, as AudioModel.speak does.

        Args:
            text: The text to speak, kept in spoken_texts.

        Returns:
            The scripted speech.

        Raises:
            AudioModelError: If the script holds an error for speech.
        """
        self.spoken_texts.append(text)
        if isinstance(self.speech, AudioModelError):
            raise self.speech
        return self.speech

    def _answer(self, request: ModelRequest) -> TurnAnswer:
        """Record the request, then give or raise the next scripted answer."""
        self.requests.append(request)
        if not self.answers:
            raise AssertionError("No answer is scripted for this recording.")
        if self.while_answering is not None:
            self.while_answering()
        answer = self.answers.pop(0)
        if isinstance(answer, AudioModelError):
            raise answer
        return answer
