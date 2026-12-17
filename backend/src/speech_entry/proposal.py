"""Proposals: the customer notes under review and their revisions."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Note:
    """One customer's purchase as the user described it, in whole Egyptian pounds.

    Attributes:
        customer_name: The customer's name as spoken, or None if not given.
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        stated_remaining: The remaining amount the user stated, or None.
    """

    customer_name: str | None = None
    products: tuple[str, ...] = ()
    total: int | None = None
    paid: int | None = None
    stated_remaining: int | None = None


@dataclass(frozen=True)
class Proposal:
    """One revision of a customer note under review.

    Attributes:
        id: The proposal's identity, a random UUID in hex.
        revision: 1 for a new proposal; one more for each change to the note.
        note: The note at this revision.
        summary: What the model said about this revision: a summary or a question.
    """

    id: str
    revision: int
    note: Note
    summary: str

    @property
    def remaining(self) -> int | None:
        """The balance still owed, calculated from the note.

        Returns:
            Total minus paid when both are known and paid does not exceed total;
            None when paid exceeds total; otherwise the remaining the user stated.
        """
        raise NotImplementedError


class ProposalStore:
    """Keeps the latest revision of a bounded number of proposals in memory.

    When a proposal beyond the capacity arrives, the one changed longest ago
    leaves. Nothing survives a restart. No method awaits, so each check and the
    write that follows it are atomic within one event loop.
    """

    def __init__(self, capacity: int = 100) -> None:
        """Create an empty store.

        Args:
            capacity: The most proposals kept at once.
        """
        raise NotImplementedError

    def create(self, note: Note, summary: str) -> Proposal:
        """Store a new proposal at revision 1.

        Args:
            note: The note the user described.
            summary: What the model said about it.

        Returns:
            The stored proposal, with a new id.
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
        self, proposal_id: str, base_revision: int, note: Note, summary: str
    ) -> Proposal:
        """Store a changed note as the proposal's next revision.

        Args:
            proposal_id: The proposal's id.
            base_revision: The revision the change was made against.
            note: The whole changed note.
            summary: What the model said about it.

        Returns:
            The proposal at its new revision.

        Raises:
            ProposalNotFound: If no proposal with that id is in the store.
            StaleRevision: If base_revision is not the current revision.
        """
        raise NotImplementedError

    def set_summary(self, proposal_id: str, revision: int, summary: str) -> Proposal:
        """Keep the proposal's revision but replace what the model said about it.

        Args:
            proposal_id: The proposal's id.
            revision: The proposal's current revision.
            summary: The model's new summary or question.

        Returns:
            The proposal at the same revision, with the new summary.

        Raises:
            ProposalNotFound: If no proposal with that id is in the store.
            StaleRevision: If revision is not the current revision.
        """
        raise NotImplementedError
