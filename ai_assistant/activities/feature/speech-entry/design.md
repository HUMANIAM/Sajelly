# Speech Entry — low-level design

Status: review proposal; no speech classes, endpoints, or behavior are implemented.
This is the entry point for the requested analysis, class/sequence design, and
planning review. Read the [analysis and decision table](analysis.md), then the
[system requirements](../../../../docs/system_requirements.md#22-speech-entry-sp),
the detail views below, and the [execution plan](execution-plan.md).
[Verification evidence](verification.md) records artifact checks and limitations.

## Goal and scope

Realize the [backend speech intent](intent.md): record one new customer, review
structured proposed details, correct by typing or named voice, resume drafts,
and explicitly confirm. Keep human confirmation and backend financial truth.
Frontend, OCR, TTS, saved-customer updates, and conversational queries are outside
this design. All unresolved policies in [analysis](analysis.md#decisions-for-ibrahims-review)
need approval before the affected implementation proceeds.

## Solution overview

The API transports audio or typed actions and obtains authorized access context.
`SpeechEntryService` coordinates durable draft operations and calls the provider
boundary `SpeechGateway` for STT followed by structured interpretation.
`DraftStore` owns draft/evidence persistence. `LedgerService` alone authorizes
confirmation, calculates financial values, and uses `LedgerStore` for an atomic
customer creation. These are responsibilities inside one backend process.

Provider output can propose fields and issues only. It has no save tool. A
separate explicit confirmation endpoint ensures that neither a model instruction
nor the transcript “save it” reaches a financial write path. The API cannot prove
a physical button was clicked; it enforces the explicit confirmation contract.

## Class views and ownership

Every designed class has one full owning view. Cross-view references are marked
as boundaries. Small transport values are specified in text rather than given
unnecessary standalone classes. Each image is generated from its adjacent source.

| View | Review question | Editable source |
| --- | --- | --- |
| [Draft data](diagrams/draft-data.svg) | Can details and evidence survive reopening without confusing a draft with a saved customer? | [Mermaid](diagrams/draft-data.mmd) |
| [Workflow contracts](diagrams/workflow.svg) | Can late or ambiguous speech change the current reviewed fields? | [Mermaid](diagrams/workflow.mmd) |
| [Confirmation contracts](diagrams/confirmation.svg) | Can retries or concurrent names produce extra financial writes? | [Mermaid](diagrams/confirmation.mmd) |

### Draft data

![Draft data classes and relationship counts](diagrams/draft-data.svg)

`Draft` owns one `CustomerFields`, at least one initial `Recording` after accepted
creation, and zero or more `Correction` records. Correction recordings are members
of the draft's recording collection and referenced by ID; typed corrections have
no recording. One correction references at most one recording; each correction
recording belongs to at most one correction. All records carry the draft's
authorized workspace through their parent. IDs are UUIDs; revisions are integers;
timestamps are UTC. List order is preserved, including product order.

`CustomerFields` contains nullable name, total, and paid and a possibly empty
product list. Monetary values are exact decimals, serialized as decimal strings;
currency is always EGP. Remaining is derived from known total/paid, otherwise
null. Product values are descriptive text; there is no product catalog or invented
per-product price. `issues` maps field paths to stable missing/unclear/invalid/
conflict codes plus explanatory text. Uncertain provider values remain unresolved
and block confirmation; deterministic validity alone does not clear uncertainty.

`Draft.state` is OPEN, PROCESSING, PROCESSING_FAILED, or CONFIRMED. OPEN can still
have blocking field issues. At most one pending operation exists per draft.
`pending` is null or {operation_id, base_revision, attempt_id, lease_until}.
Every durable state/details transition increments `revision`. All mutations use
the expected revision. Reserving an operation increments revision from r to r+1;
the attempt token's `base_revision` is that reserved PROCESSING revision r+1.
Completion requires that exact current revision and produces r+2. A correction's
audit `base_revision` separately records the caller's reviewed revision r.
Leases use database time; an expired operation transitions
to PROCESSING_FAILED before retry, so a late completion cannot mutate the draft.

`Recording` stores a private durable blob key, digest, media type, byte count,
kind (initial/correction), and processing status. Retain transcripts and bounded
interpreted output in the linked correction or initial result as inspectable
evidence. Evidence may contain an attempt error; it never asserts financial truth.

`Correction` stores source (typed/voice), target name when spoken, base/applied
revisions, explicit patch, optional recording ID, evidence, and outcome
(applied/unchanged/clarification/stale/failed). Preserve rejected attempts as
evidence without altering customer fields. Appending evidence also changes the
draft revision; it must not be reported as a customer-detail change.

### Workflow contracts

![Workflow service and provider/store interfaces](diagrams/workflow.svg)

`SpeechEntryService` owns these contracts:

| Operation | Inputs | Output and guarantees |
| --- | --- | --- |
| `submit` | Authorized context, request key, complete audio | Persist audio and initial PROCESSING draft before acknowledging. Repeating the same key/digest returns the same draft; key with different digest conflicts. |
| `resume` | Context, draft ID | Latest authorized snapshot, revision, issues, processing status, and retrievable audio/correction references |
| `correct` | Context, draft ID, expected revision, request key, typed patch OR audio | Reject ambiguous source; store attempt; no change to unstated fields. Audio begins a pending operation and returns PROCESSING. |
| `complete` | Operation/attempt token and structured result | Apply only when lease/attempt, pending operation, and base revision still match; otherwise record stale evidence. |

`Context` means authorized workspace/principal from D1. It is never supplied as
trusted identity in the body. `Audio` is bounded bytes plus metadata validated
under D5. `Snapshot` includes details, derived remaining, issues, revision, and
readiness. `Request` is a tagged typed/audio command, not an untyped bag of fields.
Request keys are scoped to workspace, draft where relevant, and operation; the
store binds a key to a payload digest and persisted result. Replay lookup occurs
before stale-revision rejection, with access still checked, so a lost successful
correction response can be recovered without applying the edit again.

`Patch` is a field-presence map over name/products/total/paid. Omitted means keep;
null or empty required values mean explicit clear with an issue. Reject unknown
fields, client-supplied remaining/currency changes, malformed numbers, non-finite
values, and multiple-customer output. Products replace the full stated list;
there is no guessed append/remove behavior. A genuinely empty patch is unchanged.
Voice interpretation returns the separately identified target plus explicit fields,
not a replacement customer assembled from model memory. D4 gates targeting rules.

`SpeechGateway.interpret(audio, context)` returns transcript, target name for
corrections, explicit proposed fields, field issues, and evidence, or a classified
failure. Its context is the specific draft snapshot and task mode, not financial
write authority. STT and LLM providers remain replaceable behind this boundary.
Malformed or inconsistent output cannot be applied; partial trustworthy values
may become a proposal with blocking issues. Provider timeouts have no automatic
financial side effects. Provider identity/model and attempt IDs accompany evidence.

`DraftStore.begin` atomically reserves the request key, checks access/revision,
and records the pending operation. Blob upload completes first; a failed metadata
transaction leaves an unreferenced blob for cleanup. The request is acknowledged
only after both are durable. `finish` atomically checks lease and revision, records
evidence, applies accepted fields/issues, clears pending state, and increments
revision. A failed attempt preserves previous fields. `get` and replay lookups
are access-scoped, as are `list` for unfinished-draft discovery and `get_audio`
for recording streams. No lock/DB transaction remains open across a provider call.

A typed correction may recover PROCESSING_FAILED into OPEN once required fields
and uncertainty are explicitly resolved; it never confirms. An explicit audio
retry reserves a fresh attempt from the current revision. A failed operation's
historical evidence remains available and cannot later apply its old result.

### Confirmation contracts

![Ledger confirmation and persistence contracts](diagrams/confirmation.svg)

`LedgerService.confirm(context, draft_id, reviewed_revision)` enters
`LedgerStore.transaction(context, draft_id)`, which locks or conditionally claims
the authoritative draft and supplies a transaction-bound store handle.
It first checks authorized access. If already confirmed with that same
`confirmed_from_revision`, return the original customer; a different revision
conflicts. Otherwise require current revision equal to the reviewed revision,
OPEN state, no pending operation, complete resolved fields, approved monetary
policy, and a fresh duplicate-name check. Never trust client `can_confirm` or
client totals for the saved result. Recompute remaining server-side.

The service uses transaction-bound `find_name` for the duplicate precheck, then
`LedgerStore.commit_new` inserts the validated customer and its opening financial values,
marks the draft CONFIRMED, sets customer ID and confirmed-from revision, and
increments revision in the same transaction. `CustomerRecord` is the immutable
confirmed snapshot for this slice, linked to exactly one source draft. Uniqueness
on source draft prevents double confirmation; uniqueness on (approved access
scope, approved name key) prevents duplicate names. Both use D1/D2's exact policy.
If separate financial tables are chosen, their creation joins this same transaction.
Draft and ledger stores must share that database and transaction boundary.

A duplicate insert rolls back the whole transaction and returns a conflict.
Other persistence failures return a failure without success claims. An uncertain
commit outcome is resolved by retrying the original draft/reviewed revision;
no second customer is created. Confirmed drafts reject further edits. Post-save
evidence access/deletion follows D6 and must not sever the draft-to-customer
idempotency link required to recognize retries.

### Proposed HTTP surface

All routes below are proposed, and share D1 access enforcement. JSON errors have
`code`, `message`, field issues when relevant, and latest revision on conflicts;
they must not disclose another workspace's records.

| Endpoint | Request | Response |
| --- | --- | --- |
| `POST /api/speech/drafts` | Multipart audio; request-key header | 202 durable PROCESSING snapshot; replay returns persisted operation result |
| `GET /api/speech/drafts` | Cursor and bounded page size | 200 authorized unfinished drafts for rediscovery after reopening |
| `GET /api/speech/drafts/{id}` | Draft ID | 200 latest snapshot and ordered correction/audio references |
| `GET /api/speech/drafts/{id}/recordings/{audio_id}` | Scoped recording ID | 200 authorized media stream; no public blob key |
| `POST /api/speech/drafts/{id}/corrections` | Revision and request key; typed JSON patch OR multipart audio | 200 typed result/unchanged; 202 durable audio attempt |
| `POST /api/speech/drafts/{id}/confirm` | JSON reviewed revision | 201 newly committed customer; 200 identical retry result |

Unsupported/oversized media returns 415/413 under D5; malformed input returns
422; stale state, pending processing, and duplicate names return 409 with distinct
codes. Async processing failure is visible in the resumed snapshot; provider
failure cannot be confused with a successful proposal. Access failures follow D1.
A small in-process runner can claim durable operations with leases on startup;
no queue service or microservice is required. Polling resume obtains completion.

## Important flows

Each sequence view shows API/service contracts, not implemented runtime behavior.
Boundary class definitions live in the class views above.

### Accept, process, correct, and resume

![Durable intake and revision-bound correction sequence](diagrams/intake-correction.svg)

[Editable Mermaid source](diagrams/intake-correction.mmd).
The draft is acknowledged before provider work begins. Each completion is bound
to an operation attempt and base revision. Resumption reads durable state rather
than recreating it from a transcript. Both typed edits and confirmation reject
PROCESSING state; once processing ends, ordinary revision conflicts still apply.

### Explicit confirmation, races, and retry

![Atomic confirmation and retry sequence](diagrams/confirm-retry.svg)

[Editable Mermaid source](diagrams/confirm-retry.mmd).
The transport review revision selects a persisted version, not a client copy.
Only the transaction's successful commit permits success. Uniqueness is checked
again in the database even if the snapshot looked ready when rendered.

## Proposed source inventory

These paths do not exist. They are implementation destinations, not links to
actual definitions. Only the existing [application entry](../../../../backend/src/app.py)
is an actual runtime definition. No behavior-free code modules are added here.

| Proposed location under `Sajelly/backend/src/` | Designed definitions |
| --- | --- |
| `speech_entry/models.py` | Draft, CustomerFields, Recording, Correction |
| `speech_entry/service.py` | SpeechEntryService |
| `speech_entry/adapters.py` | SpeechGateway and concrete STT/interpretation adapters |
| `speech_entry/store.py` | DraftStore and durable blob/pending-operation persistence |
| `speech_entry/routes.py`, `schemas.py` | HTTP operations and transport values described above |
| `ledger/service.py` | LedgerService, shared deterministic monetary/name policy |
| `ledger/store.py`, `models.py` | LedgerStore, CustomerRecord, unique constraints and transaction |

Packaging new modules and choosing a database driver belong to the implementation
slices; this design does not imply SQLModel is already installed.

## Verification

The [execution plan](execution-plan.md#verification-matrix) traces requirements
to these responsibilities and planned unit/component/integration/system evidence.
The [artifact evidence](verification.md) distinguishes the reviewed presentation
from speech-provider accuracy, application behavior, and independent approval.
