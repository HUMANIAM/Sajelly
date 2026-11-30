"""Turns recordings into proposal revisions and speaks their summaries."""

from src.speech_entry.audio_model import AudioModel, SpokenAudio
from src.speech_entry.proposal import Proposal, ProposalStore


class ProposalService:
    """Creates, corrects and speaks proposals.

    It saves nothing durably: proposals live in the store it is given.
    """

    def __init__(self, model: AudioModel, store: ProposalStore) -> None:
        """Use a model and a store.

        Args:
            model: The audio model that understands recordings and speaks.
            store: Where proposals live.
        """
        raise NotImplementedError

    async def create(self, recording: bytes) -> Proposal:
        """Create a proposal from a recording.

        Args:
            recording: The submitted WebM recording.

        Returns:
            The new proposal at revision 1: the note the model understood, or an
            empty note whose summary is the model's question.

        Raises:
            RecordingTooLarge: If the recording is larger than 25,000,000 bytes.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than 240 seconds.
            AudioModelError: If the model cannot interpret it.
        """
        raise NotImplementedError

    async def correct(
        self, proposal_id: str, base_revision: int, recording: bytes
    ) -> Proposal:
        """Correct a proposal with a spoken correction.

        Args:
            proposal_id: The proposal to correct.
            base_revision: The revision the user is looking at.
            recording: The submitted WebM recording of the correction.

        Returns:
            The next revision when the note changed. Otherwise the same
            revision, whose summary is the model's latest summary or question.

        Raises:
            RecordingTooLarge: If the recording is larger than 25,000,000 bytes.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than 240 seconds.
            ProposalNotFound: If the proposal is not in the store.
            StaleRevision: If base_revision is not the current revision.
            AudioModelError: If the model cannot interpret the correction.
        """
        raise NotImplementedError

    async def speak(self, proposal_id: str, revision: int) -> SpokenAudio:
        """Speak a proposal's summary.

        Args:
            proposal_id: The proposal whose summary to speak.
            revision: The revision the user is looking at.

        Returns:
            The summary, spoken.

        Raises:
            ProposalNotFound: If the proposal is not in the store.
            StaleRevision: If revision is not the current revision.
            AudioModelError: If the model cannot produce the audio.
        """
        raise NotImplementedError
