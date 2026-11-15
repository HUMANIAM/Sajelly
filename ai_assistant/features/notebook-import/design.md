# Notebook Import — low-level design proposal

Status: Phase 2 proposal for human design review; no classes, endpoints, tables,
or tests below exist yet. Implementation waits for separate human design approval.
The approved decisions are to include the minimal import foundation and to use
explicit reviewer confirmation for imports. No voice application is added.

Sources: [requirements](../../../docs/system_requirements.md),
[architecture](../../../backend/docs/architecture/README.md),
[epic](../../../product-backlog/epics/EPIC-001-notebook-import/README.md), and
[verification design](design-verification.md). Product behavior leads this design.

## Boundary and deployment

An independent `sajelly` Python package runs one FastAPI backend. PostgreSQL runs
in a separate database container with persistent storage, preserving the existing
architecture. A private mounted image volume retains original photos across
backend restart; it is never mounted as public static content. The Android web
client talks only to the backend. The backend's Image Adapter alone calls the
configured external image provider. No backend-to-WEBAcademy runtime dependency,
microservice, queue framework, or voice flow is introduced.

The minimal foundation supplies provisioned users/roles, sessions, customer
records, and append-only ledger history needed for imports. It does not implement
public sign-up, general customer management, purchases/payments by voice,
reporting, or deletion/correction of committed financial entries. Corrections of
saved imports require a later history-preserving ledger operation, never edits
to an imported candidate or deletion of its original ledger entry.

## Planned classes and source locations

All paths below are **proposed**, relative to `Sajelly/backend/src/sajelly/`.
They are plain text rather than links to nonexistent definitions. Repositories
contain SQL only; services own business decisions; route functions parse HTTP,
resolve authenticated actors, and map results/errors. Methods stay small and
delegate validation, persistence, and response mapping to their owning layer.

| Planned classes | Proposed module | Responsibility / requirement connection |
| --- | --- | --- |
| `Settings` | `platform/config.py` | Required DB, cookie, image, provider and upload policies; SYS-003, AD-04/07/09 |
| `User`, `UserRoleGrant`, `AuthSession` | `auth/model.py` | Provisioned identity, multiple responsibility grants, durable revocable sessions; SYS-002/003 |
| `Actor`, `LoginRequest`, `SessionView` | `auth/schema.py` | Validated login input and current authenticated actor; no client-supplied roles; SYS-003 |
| `AuthRepository`, `AuthService` | `auth/repo.py`, `auth/service.py` | Identity/session queries and password/session lifecycle; SYS-002/003 |
| `ImportPhoto`, `ExtractionAttempt`, `CandidateEntry`, `ReviewDecision` | `notebook_import/model.py` | Original source, leased extraction evidence, versioned candidates, immutable actual review decisions; IMG-001–006, SAFE-003–007 |
| `CandidateProposal`, `ExtractionResult` | `notebook_import/schema.py` | Nullable, uncertain extraction interchange; IMG-002/005, DATA-001 |
| `CandidateEditRequest`, `ConfirmEntryRequest` | `notebook_import/schema.py` | Complete editable snapshot and version-only exact-entry confirmation; IMG-003/004, SAFE-004/005 |
| `ImportRepository` | `notebook_import/repo.py` | Scoped image/candidate queries, conditional edits and extraction publication; IMG-001–006 |
| `ImportService`, `ReviewService` | `notebook_import/service.py`, `notebook_import/review_service.py` | Submission/extraction lifecycle and individual edit/reject orchestration; IMG-001–003/005/006 |
| `ImageAdapter` (Protocol) | `notebook_import/image_adapter.py` | `extract(image) -> ExtractionResult`; provider output is never authorization; IMG-002/005, AD-04 |
| `ImageStorage` | `platform/image_storage.py` | Bounded private original-image storage, retrieval and compensation; DATA-006, SYS-003 |
| `Customer`, `LedgerEntry` | `ledger/model.py` | Distinct known customers and immutable source-linked financial history; CUS-004/006, DATA-001–006 |
| `LedgerRepository`, `LedgerService` | `ledger/repo.py`, `ledger/service.py` | Current balance/history queries and atomic confirmed import; FIN-003/004, IMG-004, SAFE-002–008 |

Additional planned function modules: `app.py` composes dependencies/routes;
`platform/db.py` supplies request-scoped sessions; `platform/errors.py` defines
safe domain errors; `auth/provision.py` provides operator-controlled provisioning;
feature `route.py` files remain thin; `ledger/schema.py` shapes read-only history.
The [class-diagram index](diagrams/README.md) separates the full design into
readable responsibility views. The overview below shows only service/repository
dependencies; detailed views retain all 24 original class definitions and 32
relationships. The complete proposed public schema inventory follows below;
all remain unimplemented.

![Selective overview of planned services and repositories](diagrams/classes.svg)

[Open the overview](diagrams/classes.svg) or choose a detailed view:
[access](diagrams/README.md#identity-and-access),
[extraction](diagrams/README.md#submission-and-extraction),
[review](diagrams/README.md#review-and-confirmation),
[source evidence](diagrams/README.md#source-and-candidate-evidence), and
[ledger history](diagrams/README.md#confirmed-ledger-history).
Each SVG has a white background and a matching Mermaid source. Regenerate the
matching snapshot when its relationships or future class-definition links change.

## Identity and access

Use operator-provisioned username/password accounts. Hash passwords with Argon2
through `pwdlib`, following the [FastAPI password-hashing guidance](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/).
Use durable opaque server sessions, not the tutorial's JWT transport: a random
cookie secret maps by its stored hash to an expiring/revocable `AuthSession`.
No default password, pre-authenticated actor, trusted role header, or auth bypass.
Each request reloads enabled-user status and role grants; expired, revoked, or
disabled sessions fail before reading images or processing confirmation/replay.

Cookies are HttpOnly, SameSite=Lax, and Secure outside explicit local development.
Same-origin mutation checks and a per-session CSRF token protect cookie-authenticated
writes, including logout; login validates the configured trusted origin. Deployment
must use HTTPS, a configured origin, and bounded login attempts. Authentication
failure messages do not reveal account existence; logs exclude passwords, session
secrets, raw provider payloads, image bodies, and private financial details.

| Responsibility | Permitted operations |
| --- | --- |
| Image contributor | Submit, retry own submission, inspect own submission status/source |
| Import reviewer | Inspect review queue/source/candidates; extract, correct, reject, confirm |
| Administrator | Inspect all sources/proposals/history and omissions; provision accounts/customers through operator tools |

One person can hold several explicit grants. Administrator is not an implicit
reviewer: financial confirmation requires the reviewer grant. This minimal
deployment contains one business ledger; it makes no multi-tenant isolation claim.

## Stored state and candidate interchange

`ImportPhoto`: UUID, submitting user, server-generated storage key, content digest,
media type/size, submission key, creation time, extraction version/status, and safe
failure code. Unique `(submitter_id, submission_key)` deduplicates a request, not
arbitrary photos. A reused key with different bytes is a conflict. The original
bytes are immutable and retained while any candidate/entry references the photo.

`ExtractionAttempt`: photo/version, server lease token/deadline, bounded safe
outcome, `result_uncertainty`, `warnings`, and timestamps. The two sanitized lists
are persisted atomically with attempt outcome, including zero-candidate results;
reads join the photo's current extraction version to that attempt after restart.
There is no competing mutable summary on the photo. Unique `(photo_id, version)` preserves each attempt;
only its current unexpired lease can publish candidates. No raw provider secret
or arbitrary provider payload is persisted as an error message.

`CandidateEntry`: UUID/photo FK, current integer version, extraction version,
nullable observed customer text, explicit resolved customer UUID, entry type,
exact decimal amount, known date/details, uncertainty flags, and state. Missing
fields remain null; no customer, amount, date, or transaction type is guessed.
Keep observed values distinguishable from reviewer corrections. This is a
provisional internal `DATA-001` interchange, **not a frozen notebook syntax**.
Representative real photos and extraction accuracy targets remain acceptance gates.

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

| Object | Valid states and transition owner |
| --- | --- |
| Photo extraction | `pending → extracting → ready/failed`; ImportService controls versioned attempts |
| Candidate | `pending → pending` on edit; `pending → rejected` on reject; `pending → imported` only through LedgerService |
| Confirmed import | Immutable; replay reads its existing result, never updates financial details |

Every edit/reject includes `expected_version` and acts on stored current state.
Edits replace the complete editable snapshot; omitted fields are invalid, while
explicit null means unresolved. Each successful edit/reject increments version.
Empty strings normalize to null for nullable text, never to a valid identity.
Rejected/imported candidates cannot be edited or reconfirmed; reopening or
correcting financial history is outside this slice. A stale request returns a
conflict and the client reloads, rather than silently overwriting newer decisions.

## Public HTTP contracts

All paths are proposed under `/api`; responses use explicit DTOs and the shared
domain-error envelope pattern. Secrets and raw storage/provider internals never
appear in errors. Private resources outside the actor's scope appear unavailable.

All JSON DTOs forbid extra fields; required nullable fields must be present and
explicit null means unknown/unresolved. Omission is invalid except the documented
queue-query defaults. UUIDs, timestamps, versions and enum values are validated;
exact decimal amounts travel as strings, not binary floating-point numbers.

| Proposed DTO / module | Complete field contract |
| --- | --- |
| `LoginRequest` / `auth/schema.py` | Required username and password strings; password is input-only and never echoed/logged |
| `SessionView` / `auth/schema.py` | User ID, username, explicit responsibilities, session expiry, per-session CSRF token; no password/hash/session-cookie secret |
| `UploadSubmission` / `notebook_import/schema.py` | Multipart image bytes plus bounded nonempty submission key; MIME/decoded type/size checked; no client actor or storage key |
| `PageQuery` / `platform/schema.py` | Optional limit (default 20, range 1–100) and opaque cursor (default null); empty cursor invalid; unknown query parameters rejected |
| `ImportView` / `notebook_import/schema.py` | ID, submitting user ID, creation time, media type/size, extraction version/status, current attempt's persisted uncertainty/warnings and safe failure code, authorized source URL |
| `ImportPage` / `notebook_import/schema.py` | Items (`ImportView`), next cursor or null; authorization-scoped queue, stable creation-time/ID order |
| `ImportDetail` / `notebook_import/schema.py` | Photo (`ImportView`) and first candidate page; remaining candidates use the candidate page route |
| `CandidateProposal` / `notebook_import/schema.py` | Required nullable observed customer text, entry type, amount, known date/details; required bounded uncertainty list; provider cannot supply resolved customer ID or authorization |
| `ExtractionResult` / `notebook_import/schema.py` | Required proposal list, top-level uncertainty list, warnings list; empty proposals do not erase uncertainty |
| `ExtractionRequest` / `notebook_import/schema.py` | Required nonnegative expected extraction version only; internal lease token is never client-controlled |
| `ExtractionView` / `notebook_import/schema.py` | Photo ID, attempt version, current extraction status, candidate count, persisted uncertainty/warnings and safe failure code; no provider payload or lease token |
| `CandidateEditRequest` / `notebook_import/schema.py` | Required positive expected version and complete nullable reviewer fields: corrected customer text, resolved customer ID, entry type, amount, known date/details; no source/observed-value/state/uncertainty overwrite |
| `RejectEntryRequest`, `ConfirmEntryRequest` / `notebook_import/schema.py` | Required positive expected version only; actor, customer, exact financial snapshot and decision ID come from current server state |
| `CandidateView` / `notebook_import/schema.py` | ID, photo ID, extraction version, current version/state, observed proposal, current reviewer fields, uncertainty, nullable saved ledger-entry ID; no provider internals |
| `CandidatePage` / `notebook_import/schema.py` | Items (`CandidateView`), next cursor or null; stable candidate-ID order, scoped to the authorized photo |
| `CustomerView`, `CustomerPage` / `ledger/schema.py` | Customer ID/display name/known identifying details; page contains these items and next cursor or null; no guessed identity |
| `LedgerEntryView`, `LedgerEntryPage` / `ledger/schema.py` | Entry ID, customer/type/exact amount, nullable known date/details, source photo/candidate/decision IDs and commit time; page contains entries and next cursor or null |
| `ImportConfirmationView` / `notebook_import/schema.py` | Candidate ID, confirmed version, current version, saved `LedgerEntryView`, verified-replay boolean; no optimistic or unsaved success result |
| `ErrorEnvelope` / `platform/schema.py` | Error code, safe message, nullable field name, retryable boolean; no rejected raw values, DB/provider details, credentials or images |

Published extraction status is `pending`, `extracting`, `ready`, or `failed`;
candidate state is `pending`, `rejected`, or `imported`. GET pagination must retain
access checks and allow traversing the complete set, including zero candidates;
opaque cursors are tied to route/filter scope and never grant authorization.

| Method and route | Input / outcome | Authorization |
| --- | --- | --- |
| `POST /auth/login`, `GET /auth/session`, `POST /auth/logout` | Login/session state/revocation; cookie and CSRF controls above | Provisioned enabled account |
| `POST /notebook-imports` | Multipart photo and submission key; durable submission ID/status | Contributor |
| `GET /notebook-imports`, `GET /notebook-imports/{id}` | Scoped queue/status and complete candidate set | Own contributor; reviewer/admin queue |
| `GET /notebook-imports/{id}/candidates` | `PageQuery` → `CandidatePage`; continue source comparison through every page | Own contributor or reviewer/admin |
| `GET /notebook-imports/{id}/image` | Authorized original bytes, private no-store caching | Own contributor or reviewer/admin |
| `POST /notebook-imports/{id}/extract` | Expected extraction version; published candidates or safe failure | Reviewer |
| `PUT /notebook-imports/{id}/candidates/{candidate_id}` | `CandidateEditRequest`: expected version plus complete editable snapshot | Reviewer |
| `POST /notebook-imports/{id}/candidates/{candidate_id}/reject` | Expected candidate version; rejected state | Reviewer |
| `POST /notebook-imports/{id}/candidates/{candidate_id}/confirm` | `ConfirmEntryRequest`: expected version; saved ledger result or verified replay | Reviewer |
| `GET /ledger/customers`, `GET /ledger/customers/{id}/entries` | Existing identity choices and read-only history for review | Reviewer/admin |

Candidate routes check the candidate's actual photo association as well as its
ID. No batch-accept, unscoped image key route, write-through GET, arbitrary upload
URL fetching, customer creation, or ledger history mutation endpoint is added.
HTTP mapping: malformed input 422, missing authentication 401, forbidden action
403, absent/out-of-scope resource 404, stale state 409, upload limit 413, configured
provider unavailable/failed 503/502. New submission returns 201 (matching-key replay
200); extraction returns `ExtractionView`, edits/rejections `CandidateView`, and
confirmation `ImportConfirmationView`. Other successful reads/mutations return
200; logout returns 204 with no body. UI never maps an HTTP error to imported.

## Transactions, locks, extraction and recovery

`AuthService` commits session/provisioning operations. `ImportService` owns
submission/extraction transactions, and `ReviewService` owns edit/reject commits.
Repositories receive the session and never commit. `LedgerService.confirm_import`
alone owns the financial transaction from authorization through commit. Resolve
authentication in a separate read session so dependency reads do not accidentally
start a transaction on the mutation unit of work.

F2 delivers independently testable customer/history and ledger-locking primitives.
It does not claim complete `DEP-003` acceptance: candidate-bound decisions,
financial confirmation and replay are integrated and verified in P6 after P3–P5.
Its initial schema contains core `Customer`/`LedgerEntry` fields and explicit
entry origin; import-specific photo/candidate/decision foreign keys wait for the
real tables introduced by P3 onward. F2 tests seed clearly synthetic non-import
history in their isolated database only; F2 exposes no production financial writer,
unconfirmed mutation, fake decision/source placeholder, or dummy provenance ID.
P6 adds real provenance foreign keys, candidate/decision uniqueness, and a DB check
requiring all source/decision references for every notebook-import entry. Only
genuine non-import history can lack import references; null cannot stand in for
required imported provenance. Origin is server-controlled and cannot be patched.
Versioned migrations preserve existing history and validate constraints; they
never invent source evidence or relabel old rows as imports. Unexpected data
blocks migration pending explicit resolution. Do not rely on `create_all` to
silently skip schema changes. The class diagram depicts this final planned schema,
not a claim that F2 already contains candidate-bound foreign keys or confirmation.

For confirmation, lock the current candidate first, then its resolved customer,
in that deterministic order. Locking reads refresh previously loaded ORM state;
preloaded candidate/customer snapshots cannot authorize mutation. Verify reviewer permission, candidate/photo relation,
version, pending state, resolved identity, source availability, and complete valid
financial details. Recompute the customer's balance from history **after** the
customer lock; enforce payment limits under that lock. All import financial
writers use this rule. Then insert the exact `ReviewDecision` and `LedgerEntry`,
transition the candidate to imported, increment its version, and commit once.
No model/provider assertion or caller-supplied financial snapshot replaces these
checks. PostgreSQL row locking serializes the relevant mutations; any future
financial writer must follow the same customer lock policy. See
[PostgreSQL locking](https://www.postgresql.org/docs/current/explicit-locking.html)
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

Submission validates byte bounds and decoded image type before storing bytes;
declared MIME alone is insufficient. Store via server-generated paths and atomic
file replacement, then commit photo metadata. On a **known rolled-back** metadata
commit, compensate the just-created unreferenced object; on an unknown commit
outcome, reconcile by submission key before deleting anything. A failed cleanup
is logged by opaque IDs and retried through an operator reconciliation command,
without exposing the orphan file. Committed sources are not deleted by retries.

Extraction reserves a versioned attempt, commits that reservation, reads the
private source, then calls the Image Adapter outside DB locks with timeout and
response bounds. A configurable adapter factory loads the operator-selected
provider implementation; absent provider configuration fails honestly. No concrete
provider/model or real extraction success is claimed here. Validate normalized
results before publishing candidates in a second transaction conditional on the
same attempt. Malformed/empty/partial results expose uncertainty or failure while
keeping the original inspectable. Retry is allowed only for a failed/expired
attempt before successful candidate publication. A ready result, including zero
proposals, cannot be replaced or reset by re-extraction; the original remains
available for omission inspection. Attempt evidence is retained. Interrupted
attempts have bounded leases and explicit safe retry.

## Client and delivery connection

Proposed frontend locations are under `Sajelly/frontend/src/`: `main.tsx` and
`app/{App,routes}.tsx` compose the minimal application; `features/auth/` contains
`{api,contract,repo,service,hooks}.ts` and `ui/Login.tsx`; `features/notebook-import/`
uses the same five layers plus `ui/{ImportSubmission,ImportReview,CandidateEditor,SourceImage}.tsx`.
These are absent planned files, not implemented links or a separate voice feature.

The small Android camera control supports take/choose/cancel. Separate review
shows original photo plus all candidates, including zero results, uncertainty,
corrections and resolved customer choice. The confirm action names the exact
current entry and uses its displayed version. No optimistic imported state is
shown: successful commit or verified replay supplies that state. A stale/conflict
response reloads durable data before another action; pending/rejected/imported
entries remain distinct through restart and partial completion. Full-page source
inspection supports detecting omissions without promising automatic detection.

The [sequences](diagrams/sequences.md) cover the normal and failure paths.
Each implementing PR updates its requirement-labelled tests and the design:
replace proposed locations with clickable repository links at the reviewed commit
and actual class definition lines, using Mermaid `link` entries where supported.
Never link a diagram node to a planned path as if code existed. Verify forward
and reverse class, task, requirement, test and architecture mappings at final QA.
No real sample/provider, Android, concurrency, database, or runtime verification
has been executed for this design proposal.
