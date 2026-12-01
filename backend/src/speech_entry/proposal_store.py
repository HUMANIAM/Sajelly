"""Proposals: the customer notes under review and their revisions."""

from dataclasses import dataclass
from typing import ClassVar

from src.speech_entry.audio_model import Locale, Note


@dataclass(frozen=True)
class Proposal:
    """One revision of a customer note under review.

    Attributes:
        id: The proposal's identity, a random UUID in hex.
        revision: 1 for a new proposal; one more for each change to the note.
        note: The note at this revision.
        summary: The model's reply about this revision, including any question.
        locale: The language the note is spoken in and the currency of its
            amounts, fixed when the proposal is created.
    """

    id: str
    revision: int
    note: Note
    summary: str
    locale: Locale

    @property
    def remaining(self) -> int | None:
        """The balance still owed, calculated from the note.

        Returns:
            Total minus paid when both are known and paid does not exceed total;
            None when paid exceeds total; otherwise the remaining the user stated.
        """
        raise NotImplementedError


class ProposalNotFound(Exception):
    """No proposal with that id is in the store."""

    code: ClassVar[str] = "proposal_not_found"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the note is gone, and to start a new recording.
        """
        raise NotImplementedError


class StaleRevision(Exception):
    """The revision given is not the proposal's current revision."""

    code: ClassVar[str] = "stale_revision"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That a newer version of the note exists, and to start a new recording.
        """
        raise NotImplementedError


class RequestCancelled(Exception):
    """The request was cancelled, so its change is not saved."""

    code: ClassVar[str] = "request_cancelled"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the request was cancelled and its recording deleted.
        """
        raise NotImplementedError


class ProposalStore:
    """Keeps a bounded number of proposals under review, for the service.

    It offers only what the service needs: create, get, replace, set_summary
    and cancel. The proposals live in an in-memory database of the store's own,
    in the tables of proposal_model, whose constraints guard every change. When
    a proposal beyond the capacity arrives, the one changed longest ago leaves.
    Nothing survives a restart. No method awaits, so each check and the write
    that follows it are atomic within one event loop.

    Each change names the request that made it, and the tables keep what a
    proposal was before its last change, so a cancelled request leaves no
    change. They remember at most capacity cancelled requests.
    """

    def __init__(self, capacity: int = 100) -> None:
        """Create an empty store, in a new in-memory database.

        Args:
            capacity: The most proposals, and cancelled requests, kept at once.
        """
        raise NotImplementedError

    def create(
        self, note: Note, summary: str, locale: Locale, request_id: str
    ) -> Proposal:
        """Store a new proposal at revision 1.

        Args:
            note: The note the user described.
            summary: What the model said about it.
            locale: The note's language and currency, kept for its revisions.
            request_id: The request that created it.

        Returns:
            The stored proposal, with a new id.

        Raises:
            RequestCancelled: If the request was cancelled; nothing is stored.
        """
        raise NotImplementedError

    def get(self, proposal_id: str) -> Proposal:
        """Find a proposal's current revision.

        Args:
            proposal_id: The proposal's id.

        Returns:
            The proposal at its current revision.

        Raises:
            ProposalNotFound: If no proposal with that id is in the store.
        """
        raise NotImplementedError

    def replace(
        self,
        proposal_id: str,
        base_revision: int,
        note: Note,
        summary: str,
        request_id: str,
    ) -> Proposal:
        """Store a changed note as the proposal's next revision.

        Args:
            proposal_id: The proposal's id.
            base_revision: The revision the change was made against.
            note: The whole changed note.
            summary: What the model said about it.
            request_id: The request that made the change.

        Returns:
            The proposal at its new revision.

        Raises:
            ProposalNotFound: If no proposal with that id is in the store.
            StaleRevision: If base_revision is not the current revision.
            RequestCancelled: If the request was cancelled; nothing changes.
        """
        raise NotImplementedError

    def set_summary(
        self, proposal_id: str, revision: int, summary: str, request_id: str
    ) -> Proposal:
        """Keep the proposal's revision but replace what the model said about it.

        Args:
            proposal_id: The proposal's id.
            revision: The proposal's current revision.
            summary: The model's latest reply.
            request_id: The request that made the change.

        Returns:
            The proposal at the same revision, with the new summary.

        Raises:
            ProposalNotFound: If no proposal with that id is in the store.
            StaleRevision: If revision is not the current revision.
            RequestCancelled: If the request was cancelled; nothing changes.
        """
        raise NotImplementedError

    def cancel(self, request_id: str) -> None:
        """Make sure a request leaves no change behind.

        A later change by the request is refused. If the request already made
        a change and it is still the proposal's last change, it is undone: a
        created proposal is removed, and a corrected note and summary are
        restored to what they were before. An unknown request is remembered
        too, so cancelling a request that is still running, or cancelling
        twice, is safe.

        Args:
            request_id: The request to cancel.
        """
        raise NotImplementedError
