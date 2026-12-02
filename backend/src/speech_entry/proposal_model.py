"""The proposal tables, and the integrity rules the database enforces on them.

The tables live in an in-memory SQLite database: nothing survives the process.
Table models skip Pydantic validation, so every rule is a database constraint.
"""

from sqlalchemy import JSON, CheckConstraint, Column, Engine
from sqlmodel import Field, SQLModel


from datetime import datetime, timezone

from sqlalchemy import CheckConstraint
from sqlmodel import Field, SQLModel


class CustomerAccountDraft(SQLModel, table=True):
    """A customer's financial account awaiting review and confirmation.

    Attributes:
        id: Unique identifier (32-character UUID hex string).
        language: BCP 47 language tag of the recorded account.
        currency: ISO 4217 currency code (e.g., EGP).
        updated_at: UTC timestamp of the most recent change.
            Used to identify the least recently modified draft.
    """

    __tablename__ = "customer_account_draft"

    id: str = Field(primary_key=True)
    language: str
    currency: str
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        index=True,
    )

    __table_args__ = (
        CheckConstraint("length(id) = 32", name="ck_account_draft_id_hex"),
        CheckConstraint(
            "length(language) BETWEEN 2 AND 35",
            name="ck_account_draft_language_tag",
        ),
        CheckConstraint(
            "length(currency) = 3",
            name="ck_account_draft_currency_code",
        ),
    )

class ProposalRecord(SQLModel, table=True):
    """A proposal under review: its identity, its locale and when it last changed.

    Attributes:
        id: A random UUID in hex, 32 characters.
        language: The BCP 47 tag the note is spoken in.
        currency: The ISO 4217 code of its amounts, 3 letters.
        last_change: The store's change counter at the proposal's last change;
            unique, so the proposal changed longest ago is always one.
    """

    __tablename__ = "proposal"

    id: str = Field(primary_key=True)
    language: str
    currency: str
    last_change: int = Field(unique=True, index=True)

    __table_args__ = (
        CheckConstraint("length(id) = 32", name="ck_proposal_id_hex"),
        CheckConstraint(
            "length(language) BETWEEN 2 AND 35", name="ck_proposal_language_tag"
        ),
        CheckConstraint("length(currency) = 3", name="ck_proposal_currency_code"),
    )


class RevisionRecord(SQLModel, table=True):
    """One revision of a proposal's note, with the model's reply about it.

    A proposal's revisions are numbered from 1, once each, and always belong to
    a stored proposal; they leave with it.

    Attributes:
        proposal_id: The proposal it belongs to.
        revision: Its number, 1 for a new proposal.
        customer_name: The customer's name as spoken, or None.
        products: The products as spoken; empty if none were given.
        total: The sale's total in whole currency units, or None.
        paid: The amount paid so far in whole currency units, or None.
        stated_remaining: The remaining amount the user stated, or None.
        summary: The model's reply about this revision; never empty.
        request_id: The request that made this revision; a request makes at
            most one.
        reply_request_id: The request whose reply replaced the summary without
            a new revision, or None.
        replaced_summary: The summary that reply replaced; set exactly when
            reply_request_id is.
    """

    __tablename__ = "proposal_revision"

    proposal_id: str = Field(
        foreign_key="proposal.id", primary_key=True, ondelete="CASCADE"
    )
    revision: int = Field(primary_key=True)
    customer_name: str | None = None
    products: list[str] = Field(
        default_factory=list, sa_column=Column(JSON, nullable=False)
    )
    total: int | None = None
    paid: int | None = None
    stated_remaining: int | None = None
    summary: str
    request_id: str = Field(unique=True)
    reply_request_id: str | None = None
    replaced_summary: str | None = None

    __table_args__ = (
        CheckConstraint("revision >= 1", name="ck_revision_from_one"),
        CheckConstraint("total IS NULL OR total >= 0", name="ck_revision_total"),
        CheckConstraint("paid IS NULL OR paid >= 0", name="ck_revision_paid"),
        CheckConstraint(
            "stated_remaining IS NULL OR stated_remaining >= 0",
            name="ck_revision_stated_remaining",
        ),
        CheckConstraint("length(summary) > 0", name="ck_revision_summary"),
        CheckConstraint(
            "(reply_request_id IS NULL) = (replaced_summary IS NULL)",
            name="ck_revision_reply_undo",
        ),
    )


class CancelledRequestRecord(SQLModel, table=True):
    """A request the user cancelled, so it can save nothing later.

    Attributes:
        request_id: The cancelled request.
        cancelled: The store's change counter when it was cancelled; the
            request cancelled longest ago is forgotten first.
    """

    __tablename__ = "cancelled_request"

    request_id: str = Field(primary_key=True)
    cancelled: int = Field(unique=True, index=True)


def open_database() -> Engine:
    """Open an empty in-memory database with the proposal tables.

    Every connection of the engine shares the one database, and foreign keys are
    enforced, so a revision always belongs to a stored proposal.

    Returns:
        The engine of the new database.
    """
    raise NotImplementedError
