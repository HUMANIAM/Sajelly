# 🏛️ Sajelly Architecture

Sajelly helps workshop users record, review and manage customer and sale information through speech. A frontend communicates with one backend application that coordinates the Speech Model, Audio Decoder and storage.

## 🧭 System Views

### 🌍 System Context

![System context](diagrams/C1_system_context.svg)

[Mermaid source](diagrams/C1_system_context.mmd)

### 📦 Containers

![Containers](diagrams/C2_containers.svg)

[Mermaid source](diagrams/C2_containers.mmd)

### 🧩 Components

![Backend components](diagrams/C3_components.svg)

[Mermaid source](diagrams/C3_components.mmd)

| Component | Responsibility |
| --- | --- |
| ⚙️ [Interaction Service](interaction_service.md) | Coordinates the voice interaction. |
| 🎵 [Audio Decoder](audio_decoder.md) | Decodes recordings into the requested audio format. |
| 🧠 [Speech Model](speech_model.md) | Understands speech and speaks supplied text. |
| 🗂️ Voice Interaction Store | Holds conversation state and drafts. |
| 🎙️ Recording Object Store | Stores binary audio recordings. |
| 💰 Financial Store | Stores confirmed customer and sale records through the Confirmation Service. |

## 1. Scope and authority

The [product definition](../product_definition.md#customer-entry) and [requirements](../requirements/system_requirements.md) own the required behavior. This architecture assigns responsibilities, state ownership, collaboration, and failure boundaries for the complete Speech Entry workflow: capture, clarification, correction, review, explicit confirmation, recovery, and history.

Speech Entry covers customer and sale entry, review, correction, confirmation and retrieval. Business confirmation and durable storage are separate from the interaction layer. Image processing and subsequent payment workflows are outside this architecture's scope.

Architectural decisions are indexed in [section 7](#7-architectural-decisions).

## 2. System boundary

Sajelly owns the client, one backend application, a relational database, and durable recording storage. External speech and language providers sit outside that boundary. Backend adapters are our code, even when they call an external provider.

- **Client:** Records speech, accepts typing, presents structured details and spoken feedback, and sends explicit confirmation or cancellation. It retains the revision associated with the information being reviewed. It cannot authorize a write through a transcript or calculate authoritative financial values.
- **Backend:** Authenticates every protected operation, coordinates speech processing, manages drafts, enforces business rules, and performs confirmed writes. The same business information is available to all authorized users.
- **SQLite:** Holds access-key verifiers and actor identities, draft state and revisions, customer and sale records, processing results, confirmation receipts, and correction history.
- **Persistent recording volume:** Holds original and correction audio behind backend access checks. Recordings have stable references in the database and survive application and backend restarts.
- **External providers:** Provide speech understanding and generation through Sajelly's Speech Model adapters. They receive only the context needed for the request and cannot read our database or invoke confirmation.

One backend deployment is sufficient. These responsibilities are modules within it, not separate network services. Provider calls run outside business database transactions; durable processing state supports retry after interruption without requiring a message broker.

### External dependencies

| Dependency | Purpose |
| --- | --- |
| OpenAI API (`gpt-audio-1.5`) | External provider for the Speech Model; understands speech and speaks supplied text |
| FastAPI and Uvicorn | HTTP application and its server |
| python-multipart | Receiving recordings as form uploads |
| PyAV (bundles FFmpeg's libraries) | Decoding WebM and Matroska recordings for the Speech Model |
| httpx2 | HTTP client for calling external providers |

## 3. System structure

<a id="3-the-system-in-four-views-c4"></a>

The C4 views above show the system and its containers and components. The table below assigns logical component responsibilities within these boundaries.

The database and recording volume are complementary stores: transactions govern business state and its references, while the recording store preserves source bytes. Neither a provider response nor the client's displayed state is authoritative.

## 4. Components and responsibilities

| Component | Owns | Boundary |
| --- | --- | --- |
| API and access boundary | Validate keys and transport constraints, establish actor identity, authorize protected reads and commands, return structured results and spoken-feedback status | User identity comes from the validated key, never a posted owner field. Protected media is accessed through this boundary. |
| Speech Workflow | Recording submission and recording policy, durable processing identity, draft context, provider coordination, clarification, and spoken review | Produces candidate changes; cannot confirm records or bypass draft mutation checks. |
| Speech Model | Understand decoded speech with supplied context; return a reply and optional whole proposed note. Generate speech from supplied text. | Stateless from Sajelly's perspective. Provider adapters hide external protocols; the model cannot validate business amounts, own drafts, or confirm writes. |
| Draft Service | Latest unfinished state, revisions, unresolved issues, intended operation, correction history, and safe application of processing results | Writes unconfirmed progress only. Checks the expected revision before applying typed or interpreted changes. |
| Customer and Sale Rules | Customer identification and uniqueness semantics, required fields, financial validation, derived balance, and conflict detection | Shared by draft validation and confirmation. Model output and client calculations cannot override these rules. |
| Confirmation Service | Explicit-action boundary, current-state validation, atomic customer and sale commit, draft finalization, and confirmation replay | The sole application path to confirmed business writes. Speech interpretation has no confirmation capability. |
| Persistence boundary | Transactional access to records, draft revisions, operation results, audit events, and recording references; durable media access | Stores enforce uniqueness and conditional writes. They do not decide user intent or treat a proposed change as confirmed. |

The API routes explicit confirmation directly to the Confirmation Service. Speech Workflow invokes Draft Service and the Speech Model through its provider-neutral boundary. Draft and Confirmation services share Customer and Sale Rules and the persistence boundary; neither depends on a model's memory or on another service's rendered response.

## 5. State and interaction contracts

| State | Authority and required relationship |
| --- | --- |
| Actor | A stable user identifier resolved from a currently valid key. Key revocation removes access without erasing attribution. |
| Customer and sale | Stable identities and persisted associations. Customer matching does not itself authorize an overwrite or identify a particular sale to replace. |
| Draft | One customer's proposed information and sale, its intended operation, known source values, calculated values, issues, revision, and any selected saved target. Invalid or incomplete values can remain here for correction. |
| Processing submission | Stable submission and recording identity, intended draft, and the revision/context used for interpretation. Retries reuse this identity; selecting another draft cannot retarget the result. |
| Review bundle | A server-produced snapshot of the draft revision, proposed operation, issues, and saved target versions used for comparison. Visual and spoken presentations identify the same bundle. Receiving it does not prove that the person reviewed it. |
| Confirmation receipt | A durable result tied to the explicit command, reviewed version, intended operation, and authenticated actor. It records what was committed, independently of whether a response or spoken message arrived. |
| Evidence | Original and correction recordings plus attributable correction and confirmation history linked to the draft and resulting business record. Conversation context aids interpretation; it is not financial truth. |

Every mutating command identifies its target and expected state. Omitted fields preserve existing values; clearing a value must be an explicit correction and can make the draft invalid. Ambiguous targeting applies no customer or sale change. An empty or unchanged correction is reported as unchanged, rather than claiming a business update.

A review bundle must cover every customer and sale value whose replacement the user is being asked to approve. A client supplies the bundle reference or expected versions, not an alternative authoritative copy of those values. Authentication is still required when presenting or confirming a bundle.

## 6. Runtime interactions

### Capture and interpret

The API validates access, and Speech Workflow validates recording constraints through its application and media capabilities before a submission is accepted for processing. An upload is acknowledged as recoverable only after the audio and its database reference are durable. A stable submission identity prevents retry from creating another draft.

Speech Workflow supplies decoded WAV, the current note and the previous model reply when available to the Speech Model outside the database transaction. A successful response contains a reply and an optional whole proposed note. Draft Service retains the current note when no proposal is returned and applies customer and sale rules to proposed information. Stated amounts remain distinct from calculated values. Known information and unresolved issues are retained; no confirmed record changes.

Before applying results, Draft Service rechecks access and the expected draft revision. A late result is retained as recoverable processing evidence but cannot silently replace later corrections. An interrupted submission can be retried by an authorized user using its retained recording.

### Clarify, correct, and resume

Typed and spoken corrections use the same draft mutation boundary. The selected draft establishes context across sessions. Names, pronouns, and intended changes are interpreted against that context; ambiguity prompts clarification before mutation.

Draft Service preserves unrelated fields, recomputes dependent financial values, records the actor and source, and publishes a new revision. It distinguishes user-provided amounts from calculated remaining balance, so calculation cannot silently resolve a conflicting spoken amount.

Resume loads the latest persisted draft, unresolved issues, recording references, and correction context. Any authorized helper may continue it. Browser state, a stale conversation turn, and provider caches cannot replace that persisted state.

### Review and speak

The backend produces one review bundle for structured presentation and spoken readback. The Speech Model speaks the supplied review text on request without composing a new reply; it does not produce a different business interpretation. Repetition reads the relevant bundle without mutating the draft. Changed state requires a fresh review before confirmation.

The client checks the bundle identity and revision before presenting returned audio as current. Delayed feedback for another draft or an older revision cannot replace the active review.

Spoken feedback is available for clarification, processing failures, review, and confirmation outcomes. Text-to-speech failure is reported separately from the underlying business result. In particular, a committed record stays saved if speech delivery fails; retrying feedback does not repeat the save. Visual presentation and typing remain available, without claiming that failed spoken feedback was delivered.

### Confirm or replace

The client sends the explicit green-button action for a new entry or Overwrite for a replacement. A spoken instruction never enters this path. The Confirmation Service:

1. Establishes current authorization and checks whether this exact command already has a committed receipt. A valid retry returns that receipt before stale-version checks; it is not a new overwrite.
2. Resolves the stored review bundle and loads current draft and saved target state.
3. Checks that the draft remains unfinished, the reviewed versions still match, the customer and sale target are unambiguous, and all domain rules pass.
4. In one database transaction, protects those state checks through commit; writes the intended customer and sale changes together; preserves their identities and prior associations; appends attribution and evidence links; finalizes the draft; and stores the confirmation receipt.
5. Reports success only from the committed result. A conflict or definite transaction failure leaves confirmed business records unchanged and the draft available for renewed review or retry.

A race in customer uniqueness is a conflict to resolve, not permission to silently choose an existing person. Two different confirmation commands against the same reviewed draft cannot create two sales. Reusing a command identity with different intent or reviewed details is rejected.

After an uncertain save outcome, the client retries or queries the same command identity to reconcile its receipt. It does not create a new save instruction. Cancel and leaving without confirmation preserve unfinished progress without changing confirmed business records.

### Retrieve records and history

Protected reads return the latest saved details or latest unfinished draft and their associated evidence. Confirmation removes a draft from the unfinished list, not from history. Changing a confirmed record starts a new explicit replacement draft; it does not reopen and mutate the completed draft's reviewed snapshot.

## 7. Architectural decisions

Each ADR states its status; one without an accepted status is a proposal. Responsibility folders group decisions that serve the same contract; cross-domain decisions link their relevant requirements.

| Responsibility | Decision and tradeoff |
| --- | --- |
| System structure | [One backend with transactional and recording storage](adrs/single-backend.md): straightforward deployment and one business transaction boundary, with an explicit obligation to coordinate media durability. |
| Access | [Shared business access with individual attribution](adrs/access/shared-business-access.md): shared work without owner-based isolation; revocation and history use separate identities. |
| Customers | [Stable identities and database-enforced uniqueness](adrs/customers/stable-identity.md): safe association and correction, with conflicts resolved rather than guessed. |
| Drafts and confirmation | [Versioned review and atomic confirmation](adrs/drafts/versioned-confirmation.md): explicit state-bound confirmation and durable replay results, at the cost of revision and receipt management. |
| Drafts and evidence | [Durable progress and immutable source evidence](adrs/drafts/durable-drafts-and-evidence.md): restart recovery and traceability, with storage growth and cross-store recovery responsibilities. |
| Drafts | [Temporary proposals in a bounded store](adrs/drafts/temporary-proposals.md): interaction without persistence, at the cost of losing proposals on restart. |
| Voice invocation | [Provider invocation outside business authority](adrs/voice-invocation/provider-boundaries.md): a replaceable Speech Model and safe retries, with separate provider and business failure outcomes. |
| Voice invocation | [One Speech Model understands and speaks](adrs/voice-invocation/single-audio-model.md): one provider and speech only on request, with unchanged details resting on the model and the user's review. |
| Voice invocation | [The backend checks every recording before the model hears it](adrs/voice-invocation/server-side-recording-checks.md): encoded size and duration constraints, enforced with bounded decoding before model invocation. |

## 8. Review and implementation handoff

These are verification obligations for the receiving designer, implementer, and tester; they are not claims of executed application tests.

| Requirements | Architectural owner | Scenario that must establish the boundary |
| --- | --- | --- |
| [ACCESS-001–ACCESS-003](../requirements/access.md) | API/access and persistence | One helper resumes another's draft; revoked keys cannot read details or audio; earlier attribution survives revocation. |
| [CUST-001–CUST-003](../requirements/customers.md) and [SALE-001–SALE-003](../requirements/sales.md) | Customer and Sale Rules, database constraints | Identical-name customers remain distinct; a concurrent duplicate creation is blocked; changing paid recalculates remaining without silently resolving a supplied inconsistency. |
| [DRAFT-001–DRAFT-005](../requirements/drafts.md) | Draft and Confirmation services | Either the draft or saved replacement target changes after review; the stale confirmation writes nothing. A customer/sale failure is atomic, and retry after a lost response returns the original receipt. |
| [DRAFT-006–DRAFT-007](../requirements/drafts.md) | Draft Service and both stores | Restart during processing or after corrections; recover one draft with its acknowledged audio and history. Replacement preserves earlier evidence. |
| [VOICE-001–VOICE-006](../requirements/voice_interaction.md) | API, Speech Workflow, and Draft Service | An old recording completes after a correction or after the user selects another draft; neither newer state nor another target is overwritten. Recording limits are enforced before provider invocation; missing, invalid, ambiguous, and multiple-customer input requests clarification. |
| [SPEECH-MODEL-001 and SPEECH-MODEL-002](../requirements/speech_model.md) | Speech Model and Speech Workflow | Preserve stated information, use supplied context, distinguish clarification from technical failure, and speak supplied text without rephrasing. |
| [VOICE-007](../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) | Review bundle and speech rendering | Complete review and correction without reading; repeat without mutation; fail speech delivery after commit without repeating or misreporting the write. |

Before implementing, design the schemas and transport contracts that preserve these identities, versions, absence/clearing semantics, and error outcomes. Choose provider/model configuration through evaluation of the supplied recordings. The approved structured-name expectations and allowed text normalization required by [VOICE-001](../requirements/voice_interaction.md#voice-001--describe-one-customer) remain prerequisites for claiming complete interpretation verification; the architect does not invent those business expectations.

This documentation delivery checks requirement links, consistency between decisions and interactions, and diagram presentation. Application acceptance remains separate.
