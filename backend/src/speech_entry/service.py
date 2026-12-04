"""Coordinates the user, the audio model and the voice interaction session."""

from src.speech_entry.audio_model import AudioModel
from src.speech_entry.media import SpokenAudio, VoiceRecording
from src.speech_entry.voice_interaction_model import VoiceTurn
from src.speech_entry.voice_interaction_store import VoiceInteractionStore


class VoiceInteractionService:
    """Coordinates each voice interaction request, from the user to the answer.

    For each request it checks the business rules, delegates understanding and
    speech to the audio model and the session's turns to the voice interaction
    store, and returns the outcome to the user. It owns the order of those
    steps; each collaborator owns its own rules.

    Both collaborators are injected through their protocols, and the service
    constructs neither.
    """

    def __init__(
        self, audio_model: AudioModel, voice_interaction_store: VoiceInteractionStore
    ) -> None:
        """Coordinate through an audio model and a voice interaction store.

        Keeps both as given. The service holds no session state of its own:
        every session lives in the store, named by its voice_interaction_id.

        Args:
            audio_model: Understands recordings and speaks reports.
            voice_interaction_store: Keeps each session's turns.
        """
        raise NotImplementedError

    async def start(self, recording: VoiceRecording) -> VoiceTurn:
        """Start a voice interaction session with its first recording.

        Checks the recording with validate_recording, asks the audio model to
        propose a draft in the recording's locale, and opens a session in the
        store with the answer as its first turn and draft. An answer with no
        sale is kept too, so the user corrects it rather than starting again;
        its reply says what is missing. If the model fails, the store is not
        called.

        Args:
            recording: The submitted recording, with its locale.

        Returns:
            The session's first turn, at revision 1, with the model's answer.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            AudioModelError: If the model cannot interpret it; no session starts.
        """
        raise NotImplementedError

    async def correct(
        self, voice_interaction_id: str, recording: VoiceRecording
    ) -> VoiceTurn:
        """Correct the session's draft with a spoken correction.

        In order: checks the recording with validate_recording, gets the
        session's draft, begins the correction in the store, asks the audio
        model to apply it to the draft's answer in the recording's locale, and
        completes the correction with the answer, which becomes the draft. A
        correction the user cancels meanwhile keeps its answer, and the draft
        stays as it was. If the model fails, the correction is kept as failed,
        so the session is ready for the next one, and the draft stays as it was.

        Args:
            voice_interaction_id: The session.
            recording: The submitted recording of the correction, with its locale.

        Returns:
            The correction's turn, now the draft, with the model's answer.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            VoiceInteractionNotFound: If the session is not in the store, or
                left it while the model worked.
            OngoingCorrection: If the session already has an ongoing one.
            AudioModelError: If the model cannot interpret the correction; it
                is raised after the correction is kept as failed.
            CorrectionCancelled: If the user cancelled it while ongoing; the
                draft stays as it was.
        """
        raise NotImplementedError

    async def speak(self, report: str) -> SpokenAudio:
        """Speak a report aloud through the audio model.

        It needs no session, and the store is not called.

        Args:
            report: The text to speak.

        Returns:
            The report, spoken.

        Raises:
            AudioModelError: If the model cannot produce the audio.
        """
        raise NotImplementedError

    def cancel_correction(self, voice_interaction_id: str) -> None:
        """Cancel the session's ongoing correction; the draft stays as it was.

        Delegates to the store. The correction's own request then ends with
        CorrectionCancelled.

        Args:
            voice_interaction_id: The session.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            NoOngoingCorrection: If the session has no ongoing correction.
        """
        raise NotImplementedError
