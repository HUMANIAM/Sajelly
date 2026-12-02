"""The voice interaction session: the exchanges between the user and the audio model.

A session lives in memory only (see voice_interaction_store). Each turn keeps
the user's recording and the audio model's answer; the draft the user reviews
is the latest answer's draft. On confirmation it is copied to the ledger.
"""

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from sqlalchemy import JSON, CheckConstraint, DateTime, LargeBinary, UniqueConstraint
from sqlmodel import Field, SQLModel

from src.speech_entry.sale_model import CustomerDraft, SaleOrderDraft


def utc_now() -> datetime:
    """Return the current time, in UTC."""
    return datetime.now(timezone.utc)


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
        currency: The ISO 4217 code of the sale's amounts, given when the
            session starts and kept for all its turns.
        updated_at: When the session last gained a turn; the session updated
            longest ago leaves first when the store is full.
        completed_at: When the user confirmed the draft, or None.
    """

    __tablename__ = "voice_interaction"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    currency: str
    updated_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True), index=True
    )
    completed_at: datetime | None = Field(default=None, sa_type=DateTime(timezone=True))

    __table_args__ = (
        CheckConstraint("length(currency) = 3", name="ck_voice_interaction_currency"),
    )


class VoiceTurn(SQLModel, table=True):
    """One exchange: a recording from the user and the audio model's answer.

    Every turn is its session's next revision, counted from 1.

    Attributes:
        id: The id the client gave the request; the request is cancelled by it.
        interaction_id: The session the turn belongs to.
        revision: The session's revision this turn makes.
        language: The BCP 47 tag the recording is spoken in; it can differ
            from the session's earlier turns.
        client_audio: The recording as the client sent it.
        model_reply: The audio model's answer, a TurnAnswer as JSON.
        created_at: When the turn was recorded.
    """

    __tablename__ = "voice_turn"

    id: str = Field(primary_key=True)
    interaction_id: str = Field(
        foreign_key="voice_interaction.id", index=True, ondelete="CASCADE"
    )
    revision: int
    language: str
    client_audio: bytes = Field(sa_type=LargeBinary)
    model_reply: dict[str, Any] = Field(sa_type=JSON)
    created_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True)
    )

    __table_args__ = (
        UniqueConstraint("interaction_id", "revision", name="uq_voice_turn_revision"),
        CheckConstraint("revision >= 1", name="ck_voice_turn_revision"),
        CheckConstraint(
            "length(language) BETWEEN 2 AND 35", name="ck_voice_turn_language"
        ),
    )

    @property
    def answer(self) -> TurnAnswer:
        """The audio model's answer, as a typed model."""
        return TurnAnswer.model_validate(self.model_reply)
