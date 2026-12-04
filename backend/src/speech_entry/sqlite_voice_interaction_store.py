"""The voice interaction store, backed by SQLite through SQLModel."""

from src.speech_entry.media import VoiceRecording
from src.speech_entry.voice_interaction_model import TurnAnswer, VoiceTurn
from src.speech_entry.voice_interaction_store import MAX_VOICE_INTERACTIONS


class SqliteVoiceInteractionStore:
    """Keeps voice interaction sessions in an in-memory SQLite database.

    It satisfies VoiceInteractionStore. The sessions and their turns live in the
    tables of voice_interaction_model, whose constraints guard every change; the
    database is the store's own and does not survive the process.
    """

    def __init__(self, capacity: int = MAX_VOICE_INTERACTIONS) -> None:
        """Create an empty store, in a new in-memory database.

        Args:
            capacity: The most sessions, and cancelled corrections, kept at once.
        """
        raise NotImplementedError

    def open(self, recording: VoiceRecording, answer: TurnAnswer) -> VoiceTurn:
        """Start a session, as VoiceInteractionStore.open promises."""
        raise NotImplementedError

    def begin_correction(
        self, voice_interaction_id: str, recording: VoiceRecording
    ) -> VoiceTurn:
        """Keep an ongoing correction, as VoiceInteractionStore promises."""
        raise NotImplementedError

    def complete_correction(
        self, voice_interaction_id: str, revision: int, answer: TurnAnswer
    ) -> VoiceTurn:
        """Keep a correction's answer, as VoiceInteractionStore promises."""
        raise NotImplementedError

    def fail_correction(self, voice_interaction_id: str, revision: int) -> None:
        """Keep a failed correction, as VoiceInteractionStore promises."""
        raise NotImplementedError

    def cancel_correction(self, voice_interaction_id: str) -> None:
        """Cancel the ongoing correction, as VoiceInteractionStore promises."""
        raise NotImplementedError

    def get_draft(self, voice_interaction_id: str) -> VoiceTurn:
        """Find the session's draft, as VoiceInteractionStore promises."""
        raise NotImplementedError
