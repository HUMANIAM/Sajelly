"""State and evidence of an agent-assisted voice interaction."""

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from sqlalchemy import JSON, DateTime, LargeBinary
from sqlmodel import Field, SQLModel

from .sale_model import CustomerDraft, SaleOrderDraft


# A VoiceInteraction owns the latest unconfirmed Note, not a confirmed sale.
# Each VoiceTurn preserves its audio, language, and original model response.
# User edits change only the working Note; model replies remain evidence.
# Confirmation/form submission validates the Note and commits Customer and
# SaleOrder elsewhere. The interaction is retained for analysis and recovery.
# There is intentionally no ORM Relationship: interaction_id is the FK,
# and turns can be queried explicitly in their database-assigned ID order.


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Note(SQLModel):
    """Unconfirmed customer and sale information being reviewed."""

    customer: CustomerDraft | None = None
    sale_order: SaleOrderDraft | None = None


class VoiceInteraction(SQLModel, table=True):
    """Ongoing voice exchange with a revisable working note."""

    __tablename__ = "voice_interaction"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    note_data: dict[str, Any] | None = Field(default=None, sa_type=JSON)
    revision: int = Field(default=0)
    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        index=True,
    )
    completed_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )

    @property
    def current_note(self) -> Note | None:
        """Return the unconfirmed working note as a typed model."""
        if self.note_data is None:
            return None
        return Note.model_validate(self.note_data)

    def update_note(self, note: Note) -> None:
        """Replace the working note; never change the recorded model reply."""
        self.note_data = note.model_dump(mode="json")
        self.revision += 1
        self.updated_at = utc_now()


class VoiceTurn(SQLModel, table=True):
    """One client recording and its original model response, if available."""

    __tablename__ = "voice_turn"

    id: int | None = Field(default=None, primary_key=True)
    interaction_id: str = Field(foreign_key="voice_interaction.id", index=True)
    language: str  # BCP 47, e.g. "ar-EG"; each turn may use a different language.
    client_audio: bytes = Field(sa_type=LargeBinary)
    model_reply: dict[str, Any] | None = Field(default=None, sa_type=JSON)
    created_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
    )
