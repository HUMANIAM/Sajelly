# Notebook Import — photo intake and candidate extraction

Purpose: deliver a private original photo to reviewers and derive uncertain
candidates without authorizing a financial change. This is a design contract;
extraction quality is not established by a typed interface or diagram.

Requirements: `UX-006`, `IMG-001`, `IMG-002`, `IMG-005`, `IMG-006`, `DATA-001`,
`DATA-006`, `SYS-001`, `SYS-003`.
Architecture: [Flow D](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice),
[Photo Import Handler and Image Adapter](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#4-components-and-responsibilities),
[AD-04 and AD-09](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#7-agreed-architecture-decisions).
Typed declarations: [extraction.py](notebook_import_design/extraction.py).
Shared access/transport: [foundation](design-foundation.md).

## Components and runtime targets

Targets are relative to `Sajelly/backend/src/sajelly/`, not existing runtime files.

| Classes | Runtime target | Responsibility |
| --- | --- | --- |
| `ImportPhoto`, `ExtractionAttempt`, `CandidateEntry` | `notebook_import/model.py` | Durable original, attempt evidence and untrusted versioned candidates |
| `CandidateProposal`, `ExtractionResult` and submission/extraction views | `notebook_import/schema.py` | Nullable uncertain interchange and explicit request/results |
| `ImportRepository`, `ImportService` | `notebook_import/repo.py`, `notebook_import/service.py` | Scoped queries, submission and versioned extraction lifecycle |
| `ImageAdapter` Protocol | `notebook_import/image_adapter.py` | `extract(image) -> ExtractionResult`; external provider output is never authority |
| `ImageStorage` | `platform/image_storage.py` | Private originals, authorized retrieval and compensation |

## Original evidence and untrusted interchange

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

Supported normalized entry types are opening balance, purchase and payment; an
unknown type remains null. Known dates/details stay known values, while unknown
dates remain null rather than becoming the upload date. Financial normalization
and confirmation checks belong to the subsequent ledger-confirmation slice.

## HTTP inputs and results

## Shared transport rules

All routes are under `/api`. JSON DTOs forbid extra fields; required nullable
fields must be present, and explicit null means unknown/unresolved. Omission is
invalid except documented query defaults. Validate UUIDs, timestamps, enum values
and versions; send exact decimal amounts as strings rather than binary floats.
Secrets, private images, raw rejected values, and provider/database internals
never appear in the error envelope. An out-of-scope resource appears unavailable.

| DTO / runtime target module | Field contract |
| --- | --- |
| `UploadSubmission` / `notebook_import/schema.py` | Multipart image bytes plus bounded nonempty submission key; MIME/decoded type/size checked; no client actor or storage key |
| `ImportView` / `notebook_import/schema.py` | ID, submitting user ID, creation time, media type/size, extraction version/status, current attempt's persisted uncertainty/warnings and safe failure code, authorized source URL |
| `ImportPage` / `notebook_import/schema.py` | Items (`ImportView`), next cursor or null; authorization-scoped queue, stable creation-time/ID order |
| `ImportDetail` / `notebook_import/schema.py` | Photo (`ImportView`) and first candidate page; remaining candidates use the candidate page route |
| `CandidateProposal` / `notebook_import/schema.py` | Required nullable observed customer text, entry type, amount, known date/details; required bounded uncertainty list; provider cannot supply resolved customer ID or authorization |
| `ExtractionResult` / `notebook_import/schema.py` | Required proposal list, top-level uncertainty list, warnings list; empty proposals do not erase uncertainty |
| `ExtractionRequest` / `notebook_import/schema.py` | Required nonnegative expected extraction version only; internal lease token is never client-controlled |
| `ExtractionView` / `notebook_import/schema.py` | Photo ID, attempt version, current extraction status, candidate count, persisted uncertainty/warnings and safe failure code; no provider payload or lease token |
| `CandidateView` / `notebook_import/schema.py` | ID, photo ID, extraction version, current version/state, observed proposal, current reviewer fields, uncertainty, nullable saved ledger-entry ID; no provider internals |
| `CandidatePage` / `notebook_import/schema.py` | Items (`CandidateView`), next cursor or null; stable candidate-ID order, scoped to the authorized photo |

| Method and route | Input / outcome | Authorization |
| --- | --- | --- |
| `POST /notebook-imports` | Multipart photo and submission key; durable submission ID/status | Contributor |
| `GET /notebook-imports`, `GET /notebook-imports/{id}` | Scoped queue/status and complete candidate set | Own contributor; reviewer/admin queue |
| `GET /notebook-imports/{id}/candidates` | `PageQuery` → `CandidatePage`; continue source comparison through every page | Own contributor or reviewer/admin |
| `GET /notebook-imports/{id}/image` | Authorized original bytes, private no-store caching | Own contributor or reviewer/admin |
| `POST /notebook-imports/{id}/extract` | Expected extraction version; published candidates or safe failure | Reviewer |

Extraction states are `pending`, `extracting`, `ready`, and `failed`. Access checks
apply to every page and original-image request. Scoped cursors never authorize
access; a reviewer can traverse all candidates, including an empty result.
Candidate association is checked against the actual stored photo. No arbitrary
URL fetch or public image-key route is introduced. Submission returns 201, or 200
for matching-key replay; extraction returns `ExtractionView` with 200. Malformed
input uses 422, auth/access failures 401/403/404, stale state 409, oversized upload
413, and provider unavailable/failed 503/502; failures cannot imply ledger success.

## Storage, extraction and recovery

`ImportService` owns submission/extraction commits; repositories never commit.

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

## Contributor and reviewer experience

The Android camera control supports take/choose/cancel, without a dashboard or
voice-workflow expansion. The reviewer sees the original photo and complete
candidate set, including zero/partial results and their persisted uncertainty.
Full-page inspection supports finding omissions without automatic detection.

Runtime UI targets under `Sajelly/frontend/src/features/notebook-import/` are
`{api,contract,repo,service,hooks}.ts` and `ui/ImportSubmission.tsx`,
`ui/ImportReview.tsx`, `ui/SourceImage.tsx`. Transport, mapping, workflows, async
lifecycle and rendering keep separate responsibilities. Shared app entry targets
are `main.tsx`, `app/{App,routes}.tsx`; authentication uses the same five layers
under `features/auth/` plus `ui/Login.tsx`.

[Submission/extraction sequences](diagrams/sequences-intake.md) cover success and
recovery. Correction and financial saving are subsequent review contracts; their
[original complete context](https://github.com/HUMANIAM/Sajelly/blob/3458539/ai_assistant/features/notebook-import/design.md#transactions-locks-extraction-and-recovery)
remains available without linking to absent later-slice local files.
