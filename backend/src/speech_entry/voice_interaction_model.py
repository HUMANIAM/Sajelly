"""The voice interaction session: the exchanges between the user and the audio model.

A session lives in memory only (see voice_interaction_store). Each turn keeps
the user's recording and the audio model's answer, and its state says where it
is in the draft's lifecycle. A session always has exactly one draft. On
confirmation the draft is copied to the ledger.
"""

from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from sqlalchemy import (
    JSON,
    CheckConstraint,
    DateTime,
    Index,
    LargeBinary,
    String,
    UniqueConstraint,
    text,
)
from sqlmodel import Field, SQLModel

from src.speech_entry.sale_model import CustomerDraft, SaleOrderDraft


def utc_now() -> datetime:
    """Return the current time, in UTC."""
    return datetime.now(UTC)


class TurnState(StrEnum):
    """Where a turn is in the draft's lifecycle.

    A session's first turn starts as DRAFT. A correction starts as ONGOING
    while the model works; with the answer it becomes the DRAFT, and the turn
    it replaces becomes CORRECTED. A correction the user cancels while
    ongoing becomes CANCELLED and stays so when its answer arrives. A correction
    the model cannot answer becomes FAILED. Neither a cancelled nor a failed
    correction becomes the draft, so the session is ready for the next one.
    """

    ONGOING = "ongoing"
    DRAFT = "draft"
    CORRECTED = "corrected"
    CANCELLED = "cancelled"
    FAILED = "failed"


@dataclass(frozen=True)
class Locale:
    """The language a note is spoken in and the currency its amounts are in.

    Attributes:
        language: A BCP 47 language tag, such as "ar-EG".
        currency: An ISO 4217 currency code, such as "EGP".
    """

    language: str
    currency: str


class SaleNoteDraft(SQLModel):
    """The customer and sale the user described, not yet confirmed.

    Attributes:
        customer: The customer as understood so far, or None.
        sale_order: The sale as understood so far, or None.
    """

    customer: CustomerDraft | None = None
    sale_order: SaleOrderDraft | None = None


class TurnAnswer(SQLModel):
    """The audio model's answer to one recording.

    Attributes:
        draft: The whole draft as the model understands it after the recording,
            or None when it has none to propose.
        reply: What the model said, in the recording's language; it can ask
            about a detail that is still unclear.
    """

    draft: SaleNoteDraft | None = None
    reply: str


class VoiceInteraction(SQLModel, table=True):
    """A voice interaction session; its exchanges are its turns.

    Attributes:
        id: A random UUID in hex.
        updated_at: When the session last gained a turn; the session updated
            longest ago leaves first when the store is full.
        completed_at: When the user confirmed the draft, or None.
    """

    __tablename__ = "voice_interaction"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    updated_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True), index=True
    )
    completed_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))


class VoiceTurn(SQLModel, table=True):
    """One exchange: a recording from the user and the audio model's answer.

    Every turn is its session's next revision, counted from 1. A session has
    exactly one DRAFT turn and at most one ONGOING turn.

    Attributes:
        id: A random UUID in hex.
        voice_interaction_id: The session the turn belongs to.
        revision: The session's revision this turn makes.
        language: The BCP 47 tag the recording is spoken in; it can differ
            from the session's earlier turns.
        currency: The ISO 4217 code of the amounts in this turn's draft.
        state: Where the turn is in the draft's lifecycle.
        client_audio: The recording as the client sent it.
        model_reply: The audio model's answer, a TurnAnswer as JSON, or None
            while the turn is ongoing, if it was cancelled before it came, or
            if the model failed to answer it.
        created_at: When the turn was recorded.
    """

    __tablename__ = "voice_turn"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    voice_interaction_id: str = Field(
        foreign_key="voice_interaction.id", index=True, ondelete="CASCADE"
    )
    revision: int
    language: str
    currency: str
    state: TurnState = Field(sa_type=String(16))
    client_audio: bytes = Field(sa_type=LargeBinary)
    model_reply: dict[str, Any] | None = Field(default=None, sa_type=JSON)
    created_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True)
    )

    __table_args__ = (
        UniqueConstraint(
            "voice_interaction_id", "revision", name="uq_voice_turn_revision"
        ),
        CheckConstraint("revision >= 1", name="ck_voice_turn_revision"),
        CheckConstraint(
            "length(language) BETWEEN 2 AND 35", name="ck_voice_turn_language"
        ),
        CheckConstraint("length(currency) = 3", name="ck_voice_turn_currency"),
        CheckConstraint(
            "state IN ('ongoing', 'draft', 'corrected', 'cancelled', 'failed')",
            name="ck_voice_turn_state",
        ),
        CheckConstraint(
            "state IN ('ongoing', 'cancelled', 'failed') OR model_reply IS NOT NULL",
            name="ck_voice_turn_answered",
        ),
        # A partial unique index is SQLAlchemy's; SQLModel has none.
        Index(
            "uq_voice_turn_one_draft",
            "voice_interaction_id",
            unique=True,
            sqlite_where=text("state = 'draft'"),
        ),
        Index(
            "uq_voice_turn_one_ongoing",
            "voice_interaction_id",
            unique=True,
            sqlite_where=text("state = 'ongoing'"),
        ),
    )

    @property
    def answer(self) -> TurnAnswer | None:
        """The audio model's answer, as a typed model, or None if none came yet."""
        if self.model_reply is None:
            return None
        return TurnAnswer.model_validate(self.model_reply)
