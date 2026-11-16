"""Photo/extraction design contracts only; no I/O or workflows are implemented.

Requirements: IMG-001/002/003/005/006, DATA-001/006, UX-006, SYS-003.
Requirements: Sajelly/docs/system_requirements.md#9-importing-notebook-photographs--img
Architecture: Sajelly/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice
Architecture: Sajelly/backend/docs/architecture/README.md#4-components-and-responsibilities
LLD: Sajelly/ai_assistant/features/notebook-import/design-intake.md#original-evidence-and-untrusted-interchange
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional, Protocol, Tuple
from uuid import UUID

from .foundation import Actor, PageQuery

EntryType = Literal["opening_balance", "purchase", "payment"]
ExtractionStatus = Literal["pending", "extracting", "ready", "failed"]
CandidateState = Literal["pending", "rejected", "imported"]


@dataclass(frozen=True)
class ImageContent:
    """Bounded decoded-type-checked image contract; validation is future work; IMG-001."""

    data: bytes
    media_type: str


@dataclass(frozen=True)
class UploadSubmission:
    """Multipart input excludes client actor/storage keys; IMG-001, SYS-003."""

    image: ImageContent
    submission_key: str


@dataclass(frozen=True)
class StoredImage:
    """Internal private storage outcome, never a public storage-key API; DATA-006."""

    storage_key: str
    content_digest: str
    media_type: str
    size_bytes: int


@dataclass(frozen=True)
class ImportPhoto:
    """Immutable source snapshot; current attempt owns result warnings; IMG-001/006."""

    id: UUID
    submitter_id: UUID
    storage_key: str
    content_digest: str
    media_type: str
    size_bytes: int
    submission_key: str
    created_at: datetime
    extraction_version: int
    extraction_status: ExtractionStatus
    safe_failure_code: Optional[str]


@dataclass(frozen=True)
class ExtractionAttempt:
    """Retained attempt evidence; unique photo/version and current lease; IMG-002/005.

    Only the current unexpired lease may publish; ready results cannot be reset.
    result_uncertainty stores ExtractionResult.uncertainty, including zero results.
    Safe outcomes/warnings contain sanitized bounded text, never raw provider data.
    """

    photo_id: UUID
    version: int
    lease_token: str
    lease_expires_at: datetime
    safe_outcome: Optional[str]
    result_uncertainty: Tuple[str, ...]
    warnings: Tuple[str, ...]
    created_at: datetime
    completed_at: Optional[datetime]


@dataclass(frozen=True)
class CandidateProposal:
    """Untrusted DATA-001 interchange, not frozen notebook syntax; IMG-002/005.

    Every nullable value is required but may be explicitly unknown. A provider
    cannot supply a resolved customer ID, review state or write authorization.
    """

    observed_customer_text: Optional[str]
    entry_type: Optional[EntryType]
    amount: Optional[Decimal]
    known_date: Optional[date]
    details: Optional[str]
    uncertainty: Tuple[str, ...]


@dataclass(frozen=True)
class ExtractionResult:
    """Untrusted result: zero proposals still retains uncertainty; IMG-002/005/006."""

    proposals: Tuple[CandidateProposal, ...]
    uncertainty: Tuple[str, ...]
    warnings: Tuple[str, ...]


@dataclass(frozen=True)
class CandidateEntry:
    """Versioned snapshot; observed and corrected values stay distinct; IMG-003/005."""

    id: UUID
    photo_id: UUID
    extraction_version: int
    version: int
    observed: CandidateProposal
    corrected_customer_text: Optional[str]
    resolved_customer_id: Optional[UUID]
    entry_type: Optional[EntryType]
    amount: Optional[Decimal]
    known_date: Optional[date]
    details: Optional[str]
    uncertainty: Tuple[str, ...]
    state: CandidateState
    saved_ledger_entry_id: Optional[UUID]


@dataclass(frozen=True)
class CandidateEditRequest:
    """Required complete nullable editable snapshot; omission is invalid; IMG-003.

    Future validation requires a positive expected_version and forbids extra
    fields; explicit null remains unresolved. Source/observed/state are not input.
    """

    expected_version: int
    corrected_customer_text: Optional[str]
    resolved_customer_id: Optional[UUID]
    entry_type: Optional[EntryType]
    amount: Optional[Decimal]
    known_date: Optional[date]
    details: Optional[str]


@dataclass(frozen=True)
class RejectEntryRequest:
    """Version-only per-entry rejection contract; IMG-003, SAFE-005."""

    expected_version: int


@dataclass(frozen=True)
class ExtractionRequest:
    """Nonnegative expected version only; lease tokens are server-owned; IMG-002."""

    expected_extraction_version: int


@dataclass(frozen=True)
class ImportView:
    """Public source/status contract; URL is authorized, never a storage key; IMG-001/006."""

    id: UUID
    submitter_id: UUID
    created_at: datetime
    media_type: str
    size_bytes: int
    extraction_version: int
    extraction_status: ExtractionStatus
    uncertainty: Tuple[str, ...]
    warnings: Tuple[str, ...]
    safe_failure_code: Optional[str]
    source_url: str


@dataclass(frozen=True)
class ImportPage:
    """Scoped stable creation-time/ID page; opaque cursor is not authority; IMG-001/006."""

    items: Tuple[ImportView, ...]
    next_cursor: Optional[str]


@dataclass(frozen=True)
class CandidateView:
    """Observed/corrected current snapshot; display alone never authorizes; IMG-003/005."""

    id: UUID
    photo_id: UUID
    extraction_version: int
    version: int
    state: CandidateState
    observed: CandidateProposal
    corrected_customer_text: Optional[str]
    resolved_customer_id: Optional[UUID]
    entry_type: Optional[EntryType]
    amount: Optional[Decimal]
    known_date: Optional[date]
    details: Optional[str]
    uncertainty: Tuple[str, ...]
    saved_ledger_entry_id: Optional[UUID]


@dataclass(frozen=True)
class CandidatePage:
    """Complete comparison traverses every scoped candidate-ID page; IMG-006."""

    items: Tuple[CandidateView, ...]
    next_cursor: Optional[str]


@dataclass(frozen=True)
class ImportDetail:
    """Source plus initial candidate page; subsequent pages remain visible; IMG-006."""

    photo: ImportView
    candidates: CandidatePage


@dataclass(frozen=True)
class ExtractionView:
    """Current attempt's persisted evidence, including zero proposals; IMG-002/005/006."""

    photo_id: UUID
    attempt_version: int
    status: ExtractionStatus
    candidate_count: int
    uncertainty: Tuple[str, ...]
    warnings: Tuple[str, ...]
    safe_failure_code: Optional[str]


@dataclass(frozen=True)
class SubmissionOutcome:
    """Internal outcome maps new submission to 201, verified key replay to 200; IMG-001."""

    photo: ImportView
    verified_replay: bool


class ImageStorage(Protocol):
    """Private storage port, no file operations implemented; DATA-006, SYS-003.

    Future compensation deletes only a known unreferenced object after rollback;
    unknown metadata commit outcomes require submission-key reconciliation first.
    """

    def put_original(self, storage_key: str, image: ImageContent) -> StoredImage: ...

    def open_original(self, storage_key: str) -> ImageContent: ...

    def delete_unreferenced(self, storage_key: str) -> None: ...


class ImageAdapter(Protocol):
    """Provider port only, no selected provider or extraction quality; IMG-002/005.

    Architecture: Sajelly/backend/docs/architecture/README.md#7-agreed-architecture-decisions
    AD-04/09: only this port crosses the external image-provider boundary.
    """

    def extract(self, image: ImageContent) -> ExtractionResult: ...


class ImportRepository(Protocol):
    """SQL-only port; caller owns commit and domain decisions; IMG-001–006."""

    def find_scoped_photo(self, actor: Actor, photo_id: UUID) -> Optional[ImportPhoto]: ...

    def find_submission(
        self, submitter_id: UUID, submission_key: str
    ) -> Optional[ImportPhoto]: ...

    def insert_photo(self, photo: ImportPhoto) -> ImportPhoto: ...

    def list_scoped_photos(
        self, actor: Actor, page: PageQuery
    ) -> Tuple[ImportPhoto, ...]: ...

    def find_current_attempt(self, photo: ImportPhoto) -> Optional[ExtractionAttempt]: ...

    def reserve_extraction(
        self, photo_id: UUID, expected_version: int, attempt: ExtractionAttempt
    ) -> ExtractionAttempt: ...

    def publish_candidates(
        self, attempt: ExtractionAttempt, result: ExtractionResult, now: datetime
    ) -> Tuple[CandidateEntry, ...]: ...

    def record_extraction_failure(
        self, attempt: ExtractionAttempt, safe_code: str, now: datetime
    ) -> ExtractionAttempt: ...

    def list_candidates(
        self, photo_id: UUID, page: PageQuery
    ) -> Tuple[CandidateEntry, ...]: ...

    def lock_candidate(self, photo_id: UUID, candidate_id: UUID) -> Optional[CandidateEntry]: ...

    def replace_candidate_if_current(
        self, candidate_id: UUID, request: CandidateEditRequest
    ) -> CandidateEntry: ...

    def reject_candidate_if_current(
        self, candidate_id: UUID, expected_version: int
    ) -> CandidateEntry: ...

    def mark_imported(
        self, candidate_id: UUID, expected_version: int, ledger_entry_id: UUID
    ) -> CandidateEntry: ...


class ImportService(Protocol):
    """Submission/extraction orchestration port, behavior absent; IMG-001/002/005/006.

    Future extraction commits its lease before provider I/O, then conditionally
    publishes only the current unexpired attempt. Ready results cannot reset;
    attempts and zero-result uncertainty survive restart. No ledger writes here.
    """

    def submit_photo(self, actor: Actor, submission: UploadSubmission) -> SubmissionOutcome: ...

    def extract_candidates(
        self, actor: Actor, photo_id: UUID, request: ExtractionRequest
    ) -> ExtractionView: ...

    def get_source(self, actor: Actor, photo_id: UUID) -> ImageContent: ...

    def get_status(self, actor: Actor, photo_id: UUID) -> ImportView: ...

    def get_detail(self, actor: Actor, photo_id: UUID, page: PageQuery) -> ImportDetail: ...

    def list_imports(self, actor: Actor, page: PageQuery) -> ImportPage: ...

    def list_candidates(
        self, actor: Actor, photo_id: UUID, page: PageQuery
    ) -> CandidatePage: ...
