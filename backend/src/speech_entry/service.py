"""Turns recordings into proposal revisions and speaks their summaries."""

from src.speech_entry.audio_model import AudioModel, Locale, SpokenAudio
from src.speech_entry.proposal_store import Proposal, ProposalStore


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

    async def create(self, recording: bytes, locale: Locale) -> Proposal:
        """Create a proposal from a recording.

        Args:
            recording: The submitted WebM recording.
            locale: The language it is spoken in and the currency of its amounts.
                The model hears it in that locale, and the proposal keeps it.

        Returns:
            A proposal at revision 1 with the interpreted note and the model's
            reply, including any clarification question. If the model supplied
            no note, the proposal starts with an empty note.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than MAX_RECORDING_SECONDS.
            AudioModelError: If the model cannot interpret it.
        """
        raise NotImplementedError

    async def correct(
        self, proposal_id: str, base_revision: int, recording: bytes
    ) -> Proposal:
        """Correct a proposal with a spoken correction.

        The recording, then the proposal and its revision, are checked before
        the model is asked, so a refused correction costs no model call. The
        model hears the correction in the proposal's locale.

        Args:
            proposal_id: The proposal to correct.
            base_revision: The revision the user is looking at.
            recording: The submitted WebM recording of the correction.

        Returns:
            The proposal with the model's latest reply. A change to the note
            advances its revision even when the reply asks a question.

        Raises:
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            UnsupportedRecording: If it is not decodable WebM audio.
            RecordingTooLong: If it is longer than MAX_RECORDING_SECONDS.
            ProposalNotFound: If the proposal is not in the store.
            StaleRevision: If base_revision is not the current revision.
            AudioModelError: If the model cannot interpret the correction.
        """
        raise NotImplementedError

    async def speak(self, proposal_id: str, revision: int) -> SpokenAudio:
        """Speak a proposal's summary.

        The proposal and its revision are checked before the model is asked,
        which speaks in the proposal's language.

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
