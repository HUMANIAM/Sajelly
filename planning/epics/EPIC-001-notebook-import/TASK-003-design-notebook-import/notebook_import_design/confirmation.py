"""Confirmation/ledger design ports only; no review or financial writes exist.

Requirements: IMG-003/004, DATA-001-006, CUS-004/006, FIN-001-004, SAFE-002-008.
Requirements: Sajelly/docs/system_requirements.md#8-confirmation-and-financial-safety--safe
Architecture: Sajelly/backend/docs/architecture/README.md#4-components-and-responsibilities
Architecture: Sajelly/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice
LLD: Sajelly/ai_assistant/features/notebook-import/design-confirmation.md#atomic-commit-and-replay
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Protocol
from uuid import UUID

from .extraction import (
    CandidateEditRequest,
    CandidateView,
    EntryType,
    RejectEntryRequest,
)
from .foundation import Actor, PageQuery

EntryOrigin = Literal["notebook_import", "non_import"]


@dataclass(frozen=True)
class Customer:
    """Known identity remains distinct even when names match; CUS-004, CUS-006."""

    id: UUID
    display_name: str
    identifying_details: str | None


@dataclass(frozen=True)
class ReviewedSnapshot:
    """Exact server-read financial/source snapshot, never caller approval; SAFE-004/007."""

    customer_id: UUID
    entry_type: EntryType
    amount: Decimal
    known_date: date | None
    details: str | None
    photo_id: UUID
    source_content_digest: str


@dataclass(frozen=True)
class ReviewDecision:
    """Immutable actual reviewer confirmation, created atomically with entry; IMG-004."""

    id: UUID
    candidate_id: UUID
    photo_id: UUID
    candidate_version: int
    reviewer_id: UUID
    decided_at: datetime
    reviewed_snapshot: ReviewedSnapshot


@dataclass(frozen=True)
class LedgerEntry:
    """Append-only history snapshot; imported references are required; DATA-001-006.

    Optional provenance represents only genuine non-import foundation history.
    For notebook_import origin all three references must be present and real.
    Candidate and decision references are unique; one photo may support many
    entries. Later migrations enforce that conditional invariant; no validator or
    database constraint is implemented here, and no dummy evidence is permitted.
    """

    id: UUID
    customer_id: UUID
    entry_origin: EntryOrigin
    entry_type: EntryType
    amount: Decimal
    known_date: date | None
    details: str | None
    photo_id: UUID | None
    candidate_id: UUID | None
    decision_id: UUID | None
    committed_at: datetime


@dataclass(frozen=True)
class ConfirmEntryRequest:
    """Positive version only; current server state supplies exact values; IMG-004."""

    expected_version: int


@dataclass(frozen=True)
class CustomerView:
    """Existing customer choices exclude guessed identity; CUS-004/006, SYS-003."""

    id: UUID
    display_name: str
    identifying_details: str | None


@dataclass(frozen=True)
class CustomerPage:
    """Scoped existing-customer page; cursor grants no permission; SYS-003."""

    items: tuple[CustomerView, ...]
    next_cursor: str | None


@dataclass(frozen=True)
class LedgerEntryView:
    """Read-only history DTO; amounts serialize exactly as strings; DATA-001-006."""

    id: UUID
    customer_id: UUID
    entry_type: EntryType
    amount: Decimal
    known_date: date | None
    details: str | None
    photo_id: UUID | None
    candidate_id: UUID | None
    decision_id: UUID | None
    committed_at: datetime


@dataclass(frozen=True)
class LedgerEntryPage:
    """Read-only scoped financial history page; DATA-002/005, SYS-003."""

    items: tuple[LedgerEntryView, ...]
    next_cursor: str | None


@dataclass(frozen=True)
class ImportConfirmationView:
    """Only a durable saved result or verified exact replay may supply this; IMG-004."""

    candidate_id: UUID
    confirmed_version: int
    current_version: int
    saved_entry: LedgerEntryView
    verified_replay: bool


class ReviewService(Protocol):
    """Edit/reject orchestration only, not financial confirmation; IMG-003, SAFE-005.

    Future current-version edits replace complete editable values and increment
    version. Rejected/imported candidates are immutable; no reopen behavior.
    """

    def replace_candidate(
        self,
        actor: Actor,
        photo_id: UUID,
        candidate_id: UUID,
        request: CandidateEditRequest,
    ) -> CandidateView: ...

    def reject_candidate(
        self,
        actor: Actor,
        photo_id: UUID,
        candidate_id: UUID,
        request: RejectEntryRequest,
    ) -> CandidateView: ...


class LedgerRepository(Protocol):
    """SQL-only port; no commit/authorization/financial rules here; DATA-001-006."""

    def lock_customer(self, customer_id: UUID) -> Customer | None: ...

    def calculate_balance(self, customer_id: UUID) -> Decimal: ...

    def find_import_outcome(
        self, candidate_id: UUID
    ) -> tuple[ReviewDecision, LedgerEntry] | None: ...

    def insert_review_decision(self, decision: ReviewDecision) -> ReviewDecision: ...

    def insert_entry(self, entry: LedgerEntry) -> LedgerEntry: ...

    def list_history(
        self, customer_id: UUID, page: PageQuery
    ) -> tuple[LedgerEntry, ...]: ...

    def list_customers(self, page: PageQuery) -> tuple[Customer, ...]: ...


class LedgerService(Protocol):
    """Financial transaction-owner port; all behavior remains unimplemented.

    IMG-004, SAFE-002-008, FIN-003/004, DATA-006. Future confirm_import reloads
    current reviewer authority, locks candidate then customer, validates exact
    pending snapshot/source/customer and current balance, and commits decision,
    entry and candidate status together. Imported replay requires the original
    reviewer and exact confirmed version; F2 primitives alone cannot prove this.
    """

    def confirm_import(
        self,
        actor: Actor,
        photo_id: UUID,
        candidate_id: UUID,
        request: ConfirmEntryRequest,
    ) -> ImportConfirmationView: ...

    def get_customer_history(
        self, actor: Actor, customer_id: UUID, page: PageQuery
    ) -> LedgerEntryPage: ...

    def list_customers(self, actor: Actor, page: PageQuery) -> CustomerPage: ...
