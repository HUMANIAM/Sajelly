# Notebook Import — individual review and confirmed ledger import

Purpose: let the reviewer correct/reject candidates and explicitly authorize one
exact entry, then commit its financial outcome once with source evidence. This
is the application review/confirmation workflow, not an engineering PR review.

Requirements: `IMG-003`, `IMG-004`, `IMG-005`, `IMG-006`, `CUS-004`, `CUS-006`,
`FIN-003`, `FIN-004`, `DATA-001`–`DATA-006`, applicable `SAFE-002`–`SAFE-008`,
`SYS-003`. The approved import clarification makes reviewer confirmation sufficient;
`SAFE-001` remains applicable to spoken ledger-user changes, outside this slice.
Architecture: [Flow D](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice),
[Ledger Service and Ledger Store](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#4-components-and-responsibilities),
[safety rules](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#9-safety-and-inspection),
[AD-07–AD-09](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#7-agreed-architecture-decisions).
Typed declarations: [confirmation.py](notebook_import_design/confirmation.py).
Preceding designs: [foundation](design-foundation.md), [intake/extraction](design-intake.md).

## Components and runtime targets

Targets are relative to `Sajelly/backend/src/sajelly/`, not existing runtime files.

| Classes | Runtime target | Responsibility |
| --- | --- | --- |
| `ReviewDecision` | `notebook_import/model.py` | Immutable actual reviewer snapshot, created atomically with the saved entry |
| `CandidateEditRequest`, `ConfirmEntryRequest` and review views | `notebook_import/schema.py` | Exact-version requests and durable results |
| `ReviewService` | `notebook_import/review_service.py` | Individual correction/rejection orchestration |
| `Customer`, final `LedgerEntry` | `ledger/model.py` | Distinct customers and source-linked append-only financial history |
| `LedgerRepository`, `LedgerService` | `ledger/repo.py`, `ledger/service.py` | Current balance/history, deterministic locks and atomic confirmed import |

## Financial meaning and evidence

Supported normalized entry types are opening balance, purchase, and payment,
matching existing requirements; an uncertain type remains null. An old owed-only
amount uses an explicitly reviewed opening balance (`FIN-003`), not invented
historical purchases/payments. Decimal storage/validation rejects nonfinite,
nonpositive, out-of-range, or excess-precision amounts under the configured ledger
currency/precision; no float arithmetic or implicit currency conversion. Known
dates/details are preserved; an unknown date is null rather than the upload date.

`Customer`: UUID and identifying/display details, separate even for equal names.
Operators provision known customers; reviewers resolve to explicit existing IDs.
No name-only auto-create, merge, or first-match selection is permitted.

`ReviewDecision`: immutable UUID, candidate/photo IDs, confirmed candidate version,
reviewer ID, decision time, and exact reviewed financial/source snapshot. A confirm
decision is created only in the atomic ledger transaction. `LedgerEntry` includes
customer, type, exact amount, known date/details, photo/candidate/decision FKs and
commit time. Unique candidate and decision references prevent duplicate imports;
financial history has no update/delete endpoint. FK deletion restrictions preserve
source provenance, and balance is calculated from history rather than OCR/UI data.

## Current state authorizes mutation

| Object | Valid states and transition owner |
| --- | --- |
| Candidate | `pending → pending` on edit; `pending → rejected` on reject; `pending → imported` only through LedgerService |
| Confirmed import | Immutable; replay reads its existing result rather than modifying financial details |

Every edit/reject includes `expected_version` and acts on stored current state.
Edits replace the complete editable snapshot; omitted fields are invalid, while
explicit null means unresolved. Each successful edit/reject increments version.
Empty strings normalize to null for nullable text, never to a valid identity.
Rejected/imported candidates cannot be edited or reconfirmed; reopening or
correcting financial history is outside this slice. A stale request returns a
conflict and the client reloads, rather than silently overwriting newer decisions.

## HTTP inputs and durable outcomes

## Shared transport rules

All routes are under `/api`. JSON DTOs forbid extra fields; required nullable
fields must be present, and explicit null means unknown/unresolved. Omission is
invalid except documented query defaults. Validate UUIDs, timestamps, enum values
and versions; send exact decimal amounts as strings rather than binary floats.
Secrets, private images, raw rejected values, and provider/database internals
never appear in the error envelope. An out-of-scope resource appears unavailable.

| DTO / runtime target module | Field contract |
| --- | --- |
| `CandidateEditRequest` / `notebook_import/schema.py` | Required positive expected version and complete nullable reviewer fields: corrected customer text, resolved customer ID, entry type, amount, known date/details; no source/observed-value/state/uncertainty overwrite |
| `RejectEntryRequest`, `ConfirmEntryRequest` / `notebook_import/schema.py` | Required positive expected version only; actor, customer, exact financial snapshot and decision ID come from current server state |
| `CustomerView`, `CustomerPage` / `ledger/schema.py` | Customer ID/display name/known identifying details; page contains these items and next cursor or null; no guessed identity |
| `LedgerEntryView`, `LedgerEntryPage` / `ledger/schema.py` | Entry ID, customer/type/exact amount, nullable known date/details, source photo/candidate/decision IDs and commit time; page contains entries and next cursor or null |
| `ImportConfirmationView` / `notebook_import/schema.py` | Candidate ID, confirmed version, current version, saved `LedgerEntryView`, verified-replay boolean; no optimistic or unsaved success result |

| Method and route | Input / outcome | Authorization |
| --- | --- | --- |
| `PUT /notebook-imports/{id}/candidates/{candidate_id}` | `CandidateEditRequest`: expected version plus complete editable snapshot | Reviewer |
| `POST /notebook-imports/{id}/candidates/{candidate_id}/reject` | Expected candidate version; rejected state | Reviewer |
| `POST /notebook-imports/{id}/candidates/{candidate_id}/confirm` | `ConfirmEntryRequest`: expected version; saved ledger result or verified replay | Reviewer |
| `GET /ledger/customers`, `GET /ledger/customers/{id}/entries` | Existing identity choices and read-only history for review | Reviewer/admin |

Each candidate route checks its actual photo relationship and current reviewer
grant. No batch acceptance, write-through GET, customer-creation endpoint or
ledger history mutation endpoint is added. Edits/rejections return `CandidateView`;
confirmation returns `ImportConfirmationView`; read-only history returns its page.
Successful calls and verified replay use 200. Missing auth uses 401, forbidden
mutation 403, missing/out-of-scope resource 404, stale state 409, malformed input
422. No error is converted to an imported UI state.

## Atomic commit and replay

`ReviewService` owns edit/reject commits. Repositories receive the session and
never commit. `LedgerService.confirm_import` alone owns the financial transaction
from authorization through commit. Authenticate with a separate read session so
dependency reads do not accidentally start that mutation unit of work.

For confirmation, lock the current candidate first, then its resolved customer,
in that deterministic order. Locking reads refresh previously loaded ORM state;
preloaded candidate/customer snapshots cannot authorize mutation. Verify reviewer permission, candidate/photo relation,
version, pending state, resolved identity, source availability, and complete valid
financial details. Recompute the customer's balance from history **after** the
customer lock; enforce payment limits under that lock. All import financial
writers use this rule. Then insert the exact `ReviewDecision` and `LedgerEntry`,
transition the candidate to imported, increment its version, and commit once.
No model/provider assertion or caller-supplied financial snapshot replaces these
checks. SQLite row locking serializes the relevant mutations; any future
financial writer must follow the same customer lock policy. See
[SQLite locking](https://www.SQLite.org/docs/current/explicit-locking.html)
and [SQLAlchemy transaction ownership](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html).

If the candidate is already imported, only the original reviewer and exact
confirmed version may receive the existing result as replay. A changed version,
different confirmation actor, rejected candidate, or mismatched data conflicts;
an authorized GET can still inspect the durable outcome. A unique constraint is
the final duplicate defense, not a replacement for the locked business checks.
Known rollback returns failure without success state. A lost response after
commit is resolved by GET or exact replay; uncertain commit outcome never causes
blind compensation or a second entry. Bound lock waits; return a retryable safe
conflict after transaction rollback rather than claiming financial success.

## Review experience and traceability

The separate review workspace shows original photo and all candidates,
uncertainty, corrections and explicitly resolved customer choice. Confirmation
names the exact current entry and carries its displayed version. Only actual
commit or verified replay produces imported state. A stale/conflict response
reloads durable state before another action; pending/rejected/imported outcomes
remain distinguishable through restart and partial completion. Candidate editing
uses `ui/CandidateEditor.tsx` alongside the intake source/review components in the
same five-layer frontend feature structure. There is no added voice feature.

[Correction/confirmation sequences](diagrams/sequences-confirmation.md) cover the
normal, stale, duplicate and uncertain-commit paths. Implementing PRs add actual
class-definition/test links and verify mappings in both directions; typed design
declarations and diagrams are not executed financial, concurrency or Android
verification evidence. Runtime acceptance remains pending.
