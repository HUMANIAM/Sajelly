"""Connects the user with the audio model through a voice interaction session."""

from src.speech_entry.audio_model import AudioModel, Locale, SpokenAudio
from src.speech_entry.voice_interaction_model import VoiceTurn
from src.speech_entry.voice_interaction_store import VoiceInteractionStore


class VoiceInteractionService:
    """Starts, corrects and speaks sale drafts, and cancels a request to change one.

    Each recording and the audio model's answer become a turn of the session.
    Nothing is saved durably: sessions live in the store it is given.
    """

    def __init__(self, model: AudioModel, store: VoiceInteractionStore) -> None:
        """Use a model and a store.

        Args:
            model: The audio model that understands recordings and speaks.
            store: Where voice interaction sessions live.
        """
        raise NotImplementedError

    async def start(
        self, recording: bytes, locale: Locale, request_id: str
    ) -> VoiceTurn:
        """Start a session with its first recording.

        The recording is checked before the model is asked.

        Args:
            recording: The submitted WebM recording.
            locale: The recording's language, and the currency the session keeps.
            request_id: The id the client gave this request, to cancel it by.

        Returns:
            The session's first turn, at revision 1, with the model's answer.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than MAX_RECORDING_SECONDS.
            AudioModelError: If the model cannot interpret it.
            RequestCancelled: If the request was cancelled; nothing is kept.
        """
        raise NotImplementedError

    async def correct(
        self,
        interaction_id: str,
        revision: int,
        recording: bytes,
        language: str,
        request_id: str,
    ) -> VoiceTurn:
        """Correct the draft under review with a spoken correction.

        The recording, then the session and its revision, are checked before
        the model is asked, so a refused correction costs no model call. The
        model hears the correction in its own language, with the session's
        currency and the latest draft.

        Args:
            interaction_id: The session.
            revision: The session's latest revision, as the user last saw it.
            recording: The submitted WebM recording of the correction.
            language: The language the correction is spoken in.
            request_id: The id the client gave this request, to cancel it by.

        Returns:
            The session's new turn, at the next revision, with the model's answer.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than MAX_RECORDING_SECONDS.
            VoiceInteractionNotFound: If the session is not in the store.
            StaleRevision: If revision is not the session's latest revision.
            AudioModelError: If the model cannot interpret the correction.
            RequestCancelled: If the request was cancelled; nothing is kept.
        """
        raise NotImplementedError

    async def speak(self, interaction_id: str, revision: int) -> SpokenAudio:
        """Speak the model's latest reply about the draft.

        The session and its revision are checked before the model is asked,
        which speaks in the latest turn's language.

        Args:
            interaction_id: The session.
            revision: The session's latest revision, as the user last saw it.

        Returns:
            The reply, spoken.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            StaleRevision: If revision is not the session's latest revision.
            AudioModelError: If the model cannot produce the audio.
        """
        raise NotImplementedError

    def cancel(self, request_id: str) -> None:
        """Cancel a request to start or correct a draft.

        The request leaves no turn, whether it is still running or already
        kept, as VoiceInteractionStore.cancel guarantees. A request that is
        still running raises RequestCancelled when its work ends.

        Args:
            request_id: The id the client gave the request.
        """
        raise NotImplementedError
