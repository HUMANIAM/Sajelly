# Speech Entry — system analysis

Status: proposal for Ibrahim's review. Analysis, design, and planning are prepared;
requirements approval, architecture approval, implementation, and system
acceptance remain open. Start the review at [design.md](design.md).

## Intent and evidence

Continue the [captured backend handover](intent.md), using the
[product needs](../../../../docs/product_definition.md#speech-entry) and
[Sajelly engineering guides](../../../guides/README.md). The current request
authorizes documentation and publication of the analysis, class/sequence design,
and plan. It does not authorize implementation or test code.

The [backend](../../../../backend/src/app.py) implements only `GET /api/health`.
The [package configuration](../../../../backend/pyproject.toml) has no speech,
LLM, database, or customer workflow implementation. Earlier Notebook Import
design declarations are proposals for another feature, not reusable runtime.
No product flow was available to exercise and no supplied audio was transcribed
in this activity. Fixture expectations are user-confirmed reference data.

## System responsibilities and impact

| Responsibility | Required outcome | Current gap |
| --- | --- | --- |
| Submission and speech interpretation | One customer draft, source audio, explicit uncertainty | No upload endpoint or adapters |
| Review and correction | Structured details; named voice targeting; field-preserving typed edits | No draft model, revision control, or review endpoints |
| Durable memory | Draft, recordings, corrections survive restarts | No stores or storage lifecycle |
| Financial truth | Backend-calculated balance and validated explicit save | No Ledger Service, database, duplicate constraint, or transaction |
| Access | Consistent access to draft, audio, and saved result | Speech policy unresolved; notebook shared access cannot be reused |

The [existing proposed architecture](../../../../backend/docs/architecture/README.md)
offers useful responsibility boundaries: adapters isolate providers; the
orchestrator coordinates; Ledger Service validates and commits; stores persist.
Its audio-only output, read-only first release, and later voice confirmation
conflict with the current product intent. This design proposes structured JSON,
new-customer entry, and button confirmation for speech. TTS and balance questions
are outside this slice. The architecture owner must approve these explicit
changes before implementation; the old architecture is not silently rewritten.
Its references to absent SAFE/DATA/CUS requirements do not supply speech rules.

## Requirements and acceptance references

The evolving [system requirements](../../../../docs/system_requirements.md#22-speech-entry-sp)
own the proposed speech behavior and acceptance conditions. Existing notebook IDs
retain their meaning. [The verification matrix](execution-plan.md#verification-matrix)
maps every speech requirement to a design responsibility and future evidence.

All four [audio fixtures](../../../../product-backlog/data/voice_entry/audio_transcript.json)
must be exercised through real STT and interpretation before claiming speech
acceptance. Expected (total, paid, remaining) values are (15000, 3000, 12000),
(30000, 20000, 10000), (7500, 4000, 3500), and (5000, 1200, 3800) EGP. The second
fixture contains four products. These examples do not resolve general financial
limits, spelling normalization, or recognition quality outside this dataset.

## Decisions for Ibrahim's review

These are proposals, not agreed product rules. Affected slices remain gated.

| Decision | Proposed direction | What approval resolves |
| --- | --- | --- |
| D1 — access and duplicate scope | Use one explicitly identified business workspace; authorize every draft/audio/customer operation within it. Choose the actual sign-in or development access mechanism before exposing data. | Who can act and whether name uniqueness is per business; no anonymous/shared-access assumption |
| D2 — matching names and concurrent drafts | Preserve display text; derive a key with Unicode NFC, trimmed and collapsed whitespace. Do not fold Arabic spelling variants or infer identity. Allow duplicate drafts; serialize uniqueness at confirmation. | Exact normalization and uniqueness scope; whether duplicate draft warnings are desired |
| D3 — financial limits | Exact decimal EGP amounts with at most two fractional digits, total greater than zero, and 0 < paid <= total. Treat a conflicting spoken remaining amount as an issue, never an alternative calculation. | Overpayment, precision, bounds, and whether conflicting remaining needs explicit acknowledgement |
| D4 — correction targeting | Require a spoken target matching the current draft name under D2. For renaming, require both old target and explicit new name. Reject omitted/wrong targets without mutation. Typing can fill a missing name. | Wrong/absent name UX, rename semantics, and recovery when the initial name is missing |
| D5 — failures and retries | Keep acknowledged draft state; return a recoverable processing failure and permit explicit retry of stored audio or a new recording. Empty speech cannot change fields. | User recovery flow, supported formats, byte/duration limits, provider timeout and attempt limits |
| D6 — retention | Retain initial/correction audio and edits while unfinished. Choose an explicit post-confirmation retention/deletion policy and access rules before live use. | What persists after saving, when it expires, and who may inspect it |
| D7 — architecture | Approve structured responses and button confirmation using the existing one-backend, adapter, store, and ledger responsibilities. | Replaces audio-only and voice-confirmation assumptions for this slice only |

Provider choice, database engine, and exact upload limits require an implementer
proposal and evidence; no model or latency claims are made here. Monetary and
matching policies must become one agreed deterministic contract, used by both
validation and persistence, before implementing confirmation.

## State and risk analysis

Persisted draft revision and authorized workspace are authoritative. A returned
form is a snapshot; provider output is untrusted evidence. The database customer
and uniqueness constraint are authoritative after saving. Remaining balance and
`can_confirm` are derived, never authorization tokens.

| Risky permutation | Required design response |
| --- | --- |
| Missing, null, or empty correction | Distinguish omitted fields from explicit clear; empty patch reports unchanged |
| Typed edit while STT/LLM is running | Apply only against the operation's original draft revision; stale result remains evidence, never overwrites newer values |
| Two simultaneous corrections | Compare-and-swap revision; loser reloads and reviews rather than merging silently |
| Confirm while correction runs | Pending operation is durable; confirmation is blocked until processing resolves or is marked failed |
| Two drafts with same customer name | Recheck inside save transaction; unique key decides race |
| Lost confirmation response | Draft-to-customer relation returns original result on the same reviewed-version retry |
| Process crash during provider call | Pending operation remains visible; lease expiry marks failure and enables retry; late attempt cannot apply |
| Upload interrupted before acknowledgement | No accepted recording is promised until durable audio and metadata exist; orphan blobs are reclaimed |

An empty patch or repeat save can return `unchanged` or the original result,
respectively. Neither may claim a new mutation. The browser button is a trigger;
the backend still verifies access, current revision, complete valid fields,
no pending processing, and no conflicting saved name.
