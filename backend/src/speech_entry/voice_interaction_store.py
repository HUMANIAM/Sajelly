"""The voice interaction store: where the service keeps its sessions.

It offers only what the voice interaction service needs.
SqliteVoiceInteractionStore implements it.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar, Protocol

from src.speech_entry.errors import SajellyError
from src.speech_entry.media import VoiceRecording
from src.speech_entry.voice_interaction_model import TurnAnswer, VoiceTurn

MAX_VOICE_INTERACTIONS = 100


@dataclass(eq=False)
class VoiceInteractionNotFound(SajellyError):
    """No session with that id is in the store."""

    code: ClassVar[str] = "voice_interaction_not_found"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "الملاحظة دي مبقتش موجودة. ابدأ تسجيل جديد.",
    }


@dataclass(eq=False)
class OngoingCorrection(SajellyError):
    """The session already has an ongoing correction."""

    code: ClassVar[str] = "ongoing_correction"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "لسه بنفهم التصحيح اللي فات. استنى شوية أو ألغيه.",
    }


@dataclass(eq=False)
class NoOngoingCorrection(SajellyError):
    """The session has no ongoing correction to cancel."""

    code: ClassVar[str] = "no_ongoing_correction"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "مفيش تصحيح شغال دلوقتي، والملاحظة زي ما هي.",
    }


@dataclass(eq=False)
class CorrectionCancelled(SajellyError):
    """The correction was cancelled while ongoing; it does not become the draft."""

    code: ClassVar[str] = "correction_cancelled"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "تم إلغاء الطلب",
    }


class VoiceInteractionStore(Protocol):
    """Keeps voice interaction sessions transient and bounded.

    Transient: sessions live in memory only and do not survive the process.
    Bounded: at most MAX_VOICE_INTERACTIONS at once; when one more starts, the
    session updated longest ago leaves.

    It keeps every turn: the user's recording and the model's answer. A session
    always has exactly one draft, and at most one ongoing correction. No
    method awaits, so each check and the write that follows it are atomic
    within one event loop.
    """

    def open(self, recording: VoiceRecording, answer: TurnAnswer) -> VoiceTurn:
        """Start a session with its first turn, the draft, at revision 1.

        Args:
            recording: The user's recording, with its locale.
            answer: The audio model's answer to the recording.

        Returns:
            The first turn; its voice_interaction_id names the new session.
        """

    def begin_correction(
        self, voice_interaction_id: str, recording: VoiceRecording
    ) -> VoiceTurn:
        """Keep a correction as ongoing, at the next revision, before the model.

        Args:
            voice_interaction_id: The session.
            recording: The user's recording, with its locale.

        Returns:
            The correction's turn, ongoing.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            OngoingCorrection: If the session already has an ongoing one.
        """

    def complete_correction(
        self, voice_interaction_id: str, revision: int, answer: TurnAnswer
    ) -> VoiceTurn:
        """Keep the model's answer on a correction's turn.

        An ongoing turn becomes the draft, and the draft it replaces becomes
        corrected. A cancelled turn keeps the answer and stays cancelled.

        Args:
            voice_interaction_id: The session.
            revision: The correction's revision, from begin_correction.
            answer: The audio model's answer to the correction.

        Returns:
            The correction's turn, now the draft.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            CorrectionCancelled: If the correction was cancelled; its answer is
                kept, and the draft stays as it was.
        """

    def fail_correction(self, voice_interaction_id: str, revision: int) -> None:
        """Keep that the audio model could not answer a correction.

        An ongoing turn becomes failed and keeps its recording, with no answer.
        A turn the user cancelled meanwhile stays cancelled. Either way the
        draft stays as it was, and the session is ready for the next correction.

        Args:
            voice_interaction_id: The session.
            revision: The correction's revision, from begin_correction.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
        """

    def cancel_correction(self, voice_interaction_id: str) -> None:
        """Cancel the session's ongoing correction.

        The draft stays as it was. The first draft can never be cancelled.

        Args:
            voice_interaction_id: The session.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
            NoOngoingCorrection: If the session has no ongoing correction.
        """

    def get_draft(self, voice_interaction_id: str) -> VoiceTurn:
        """Find the session's draft, the turn every correction applies to.

        Args:
            voice_interaction_id: The session.

        Returns:
            The draft's turn; its answer holds the draft and the model's reply.

        Raises:
            VoiceInteractionNotFound: If the session is not in the store.
        """
