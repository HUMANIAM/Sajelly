# Sajelly — Interaction Layer Backend Design

**Task:** [TASK-015](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-015-backend-design.md)  
**Inputs:** [Intent](intent.md) · [Analysis](analysis.md#applicable-requirements) · [Architecture](../../../../docs/architecture/interaction-layer.md) · [Architecture review](architecture.md#open-items)  
**Diagrams:** [classes](diagrams/backend-classes.puml) · [proposal sequence](diagrams/backend-turn-sequence.puml). The Contributor renders the images.

Nothing here is implemented yet. Every path below is **planned**.

## 1. Goal and scope

The backend realizes the architecture's **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules**. It offers three operations on a proposal:

- **create** a proposal from a recording
- **correct** it with another recording
- **speak** its summary when the user asks

It covers:
- [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details): the note, its summary, and failures explained in plain language

It does **not**:
- store anything durably, authenticate, or save on Confirm
- recover from failures
- validate amounts or report inconsistencies ([analysis](analysis.md#changes-and-exclusions))

Confirm and Cancel send no request.

## 2. Worked example

طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP (fixture `speech_001`).

1. The user's recording goes to `POST /proposals`.
2. The backend checks that it is a WebM recording of at most 25,000,000 bytes and at most 240 s, and decodes it to WAV.
3. The audio model returns the whole note and a summary.
4. The backend calculates remaining 12,000, stores revision 1, and returns the note and summary.
5. The user taps Play. The client calls `/speak` with revision 1 and plays the audio.
6. The user taps **تصحيح** and says «هو دفع ٤ آلاف مش ٣». The recording goes to `POST /proposals/{id}/corrections` with `base_revision` 1.
7. The model returns the whole corrected note (paid 4,000, everything else as before) and a new summary. The backend recalculates remaining 11,000 and returns revision 2.

## 3. Physical structure

All planned. One feature package, named after the route. It replaces #57's split between `src/voice_entry/` and `src/adapters/audio_model/`: the slice has one feature, so its provider adapter lives with it.

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| `pyproject.toml` | Existing. Adds runtime `av`, `httpx2` and `python-multipart`; finds packages under `src` but leaves out the test packages; test locations from §7. |
| `src/app.py` | Existing. Includes the speech-entry router; answers a malformed request with 400 and its human message, so that 422 keeps one meaning. |
| `src/speech_entry/route.py` | The three endpoints (§4.1). Reads the request, calls the service, maps its errors to statuses. No rules. |
| `src/speech_entry/schema.py` | Request and response DTOs, and the `{detail}` error body. |
| `src/speech_entry/messages.py` | The human message for each failure, filled in with its context (§4.1). |
| `src/speech_entry/errors.py` | The service's errors, one per status (§4.4). |
| `src/speech_entry/media.py` | `validate_recording()`: size, WebM signature, decoding to WAV, duration. |
| `src/speech_entry/proposal.py` | `Note`, `Proposal`, the balance rule and `ProposalStore`: temporary, in-memory, bounded. |
| `src/speech_entry/audio_model.py` | The provider contract: the `AudioModel` protocol and its DTOs. |
| `src/speech_entry/openai_audio_model.py` | The adapter for `gpt-audio-1.5`, over HTTP with `httpx2`, without an SDK. |
| `src/speech_entry/fake_audio_model.py` | `FakeAudioModel`: scripted replies; records what it was asked. Used by tests, and by local or CI runs without a key. |
| `src/speech_entry/settings.py` | Which audio model to use, its name and voice, and the API key, from the environment. |
| `src/speech_entry/service.py` | `ProposalService`: create, correct and speak, each in order (§5). |

Tests sit beside the package (§7). There is no `repo.py`: nothing is stored durably.

## 4. Contracts

### 4.1 HTTP contract

This design owns the contract; the frontend design references this section. The Contributor agreed it during the review of #105 (2026-11-30). It replaces the single `/turns` endpoint agreed in #82:
- the proposal is a resource
- speech is a separate action the user triggers
- every failure carries a human message

```
/api/speech-entry
└── proposals
    └── {proposal_id}
        ├── corrections
        ├── speak
        └── confirmation   (future slice, not in this design)
```

| Endpoint | Request | 200 response |
| --- | --- | --- |
| `POST /proposals` | `multipart/form-data`: `audio` (WebM) | `ProposalResponse` |
| `POST /proposals/{id}/corrections` | `multipart/form-data`: `audio` (WebM), `base_revision` (integer ≥ 1) | `ProposalResponse` |
| `POST /proposals/{id}/speak` | JSON `{"revision": int}` | `audio/mpeg` body: the proposal's summary, spoken |

```
ProposalResponse
{ "proposal": { "id": string, "revision": int,
                "name": string|null, "products": string[],
                "total": int|null, "paid": int|null, "remaining": int|null,
                "currency": "EGP" },
  "summary": string }

errors  { "detail": string }      a human message in Egyptian Arabic
```

- **`summary`** is the model's reply, in Egyptian Arabic. After an update it summarizes the note. After a clarification it is the model's question, and the note and revision are unchanged.
- **`null`** means the user did not give that detail; the client shows «غير محدد». `products` is `[]` when none were given.
- **Revision:** a new proposal starts at 1. A correction that changes the note adds 1. A clarification, or a correction that changes nothing, keeps the current revision.
- **Speak** reads the summary stored with the proposal's current revision; `revision` must be that revision.

| Status | When | `detail` carries |
| --- | --- | --- |
| 400 | A malformed request: no `audio`; `base_revision` or `revision` is not an integer ≥ 1 | our problem, not the user's |
| 413 | `audio` is larger than 25,000,000 bytes | the actual size and the limit |
| 415 | `audio` is not a decodable WebM recording, including an empty file | that the recording could not be heard |
| 422 | The decoded audio is longer than 240 s | the actual length and the limit |
| 404 | The proposal does not exist: never created, expired, or lost in a restart | that the note is gone, and why |
| 409 | `base_revision` or `revision` is not the current revision | that a newer version of the note exists |
| 503 | The real model is selected but has no API key | our problem, not the user's |
| 502 | The provider is unreachable, returns an error, or replies in an unusable shape | what failed, and that the note did not change |

**Order:** checks run in the table's order, from 400 down to 502. Every recording problem is reported before the proposal is looked up. Starlette receives the whole form before the size check runs.

**Messages:** `detail` is written for the person first.
- **Plain language:** short Egyptian Arabic, saying what went wrong and what to do next, filled in with the context the backend knows. No model is called for it.
- **Logs:** a separate technical English line, never shown to the user.
- **Spoken version:** a fixed, pre-voiced clip per status, played on tap. It belongs to the frontend design (TASK-018).
- **Wording:** product copy, drafted below for the Contributor's approval. Tests assert the status and that `detail` names the context, such as the actual length.

| Status | Draft `detail` |
| --- | --- |
| 400, 503 | «حصلت مشكلة عندنا، مش منك. جرّب تاني بعد شوية.» |
| 413 | «حجم التسجيل {size} ميجا، والحد ٢٥ ميجا. سجّل تاني وخليه أقصر.» |
| 415 | «مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.» |
| 422 | «التسجيل طوله {minutes} دقايق و{seconds} ثانية، والحد ٤ دقايق. سجّل تاني وخليه أقصر.» |
| 404 | «الملاحظة دي مبقتش موجودة، عشان عدّى عليها أكتر من ساعة أو الخدمة اتقفلت. ابدأ تسجيل جديد.» |
| 409 | «في نسخة أحدث من الملاحظة دي. ابدأ تسجيل جديد.» |
| 502 | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |

### 4.2 Provider contract (`audio_model.py`)

The adapter mirrors the three endpoints.

```python
@dataclass(frozen=True)
class AudioInput:          # decoded recording: WAV, mono, 24 kHz, 16-bit
    wav: bytes

@dataclass(frozen=True)
class ModelReply:
    note: Note | None      # the whole note, or None for a clarification
    summary: str           # the summary of that note, or the question

@dataclass(frozen=True)
class SpokenAudio:
    mime: str              # audio/mpeg
    data: bytes

class AudioModelError(Exception): ...   # unreachable, error status or unusable reply

class AudioModel(Protocol):
    async def propose(self, audio: AudioInput) -> ModelReply: ...
    async def correct(self, audio: AudioInput, current: Note) -> ModelReply: ...
    async def speak(self, text: str) -> SpokenAudio: ...
```

- **`propose` and `correct`** ask the model to call the `update_note` function with the **whole** note, or to answer with a question when it is unsure. They return the note (or `None`) and the model's summary.
- **Unusable replies:** `AudioModelError` covers invalid JSON, wrong types, an unknown function, an amount that is not a whole, non-negative number of pounds, or an empty summary. The adapter validates the function arguments itself (§6).
- **`speak`** asks the same model to read a summary aloud, and raises `AudioModelError` when no usable audio comes back.
- **No authority:** none of the operations can save anything. The model sees only the current note, never other proposals.

**`FakeAudioModel(replies, speech=...)`:**
- **`replies`:** a sequence of `ModelReply` or `AudioModelError`. Each `propose` or `correct` call takes the next one, and returns it or raises it.
- **`speech`:** a `SpokenAudio` that every `speak` returns, or an `AudioModelError` that every `speak` raises.
- **Recording:** it keeps `requests` (the operation, `AudioInput` and current note) and `spoken` (each text).
- **Misuse:** a call after the script is used up raises `RuntimeError`. That is a test error, not a provider failure.

### 4.3 Proposal and balance (`proposal.py`)

- **`Note`:** `name`, `products`, `total`, `paid`, `stated_remaining`; the currency is always EGP.
- **`Proposal`:** `id` (a random UUID in hex), `revision`, `note`, `summary`, and `remaining`, calculated:
  - `total − paid` when both are known and `paid ≤ total` ([SALE-002](../../../../docs/requirements/sales.md#sale-002--financial-rules); calculated is authoritative, [SALE-003](../../../../docs/requirements/sales.md#sale-003--financial-consistency))
  - `null` when both are known and `paid > total`
  - the remaining the user stated, when total or paid is unknown
  - otherwise `null`
- **Amounts are taken as stated.** SALE-002's limits (zero, above 100,000, overpayment) and SALE-003's inconsistency report belong to the deferred issues list ([analysis](analysis.md#changes-and-exclusions)), so this slice does not realize them.
- **A correction replaces the whole note.** Each model reply is a complete note and becomes the next revision; there is no merging. Keeping unrelated details unchanged ([DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)) is therefore the model's job, and the user checks it on review. The real-provider tests are its evidence (§7).
- **`ProposalStore(capacity=100, ttl=60 min, clock=now)`:**
  - `create(note, summary)` stores revision 1.
  - `get(id)` returns the live proposal, or raises `ProposalNotFound` when it is unknown or expired.
  - `replace(id, base_revision, note, summary)` stores the next revision, or raises `StaleRevision` when the base is no longer current.
  - `set_summary(id, revision, summary)` keeps the revision but stores a clarification's question as its summary.
  - None of them awaits, so each check and its write are atomic in the single event loop.
  - When full, the store evicts the proposal changed longest ago. The injected `clock` lets tests expire a proposal without waiting.

### 4.4 Service contract (`service.py`, `errors.py`)

```python
class ProposalService:
    def __init__(self, model: AudioModel, store: ProposalStore) -> None: ...
    async def create(self, recording: bytes, is_connected: Connected) -> Proposal: ...
    async def correct(self, proposal_id: str, base_revision: int,
                      recording: bytes, is_connected: Connected) -> Proposal: ...
    async def speak(self, proposal_id: str, revision: int) -> SpokenAudio: ...

Connected = Callable[[], Awaitable[bool]]
```

| Error (`errors.py`) | Status |
| --- | --- |
| `RecordingTooLarge(size)` | 413 |
| `UnsupportedRecording` | 415 |
| `RecordingTooLong(duration)` | 422 |
| `ProposalNotFound` | 404 |
| `StaleRevision` | 409 |
| `AudioModelNotConfigured` | 503 |
| `AudioModelError` | 502 |

- **Route:** it builds the service through a FastAPI dependency and passes `request.is_disconnected`, negated, as `is_connected`. It turns each error into its status and its `messages.py` text.
- **Tests:** system tests override that dependency with a `FakeAudioModel`; component tests construct the service directly.
- **Choosing the model** (`settings.py`):
  - `SAJELLY_AUDIO_MODEL` is `openai` (the default) or `fake`.
  - `openai` needs `OPENAI_API_KEY`. Without it, the model step raises `AudioModelNotConfigured`.
  - `SAJELLY_OPENAI_MODEL` defaults to `gpt-audio-1.5` and `SAJELLY_OPENAI_VOICE` to `coral`.
  - `fake` uses a fixed script: the طارق حسين note, then the payment correction. This is for local and CI runs; TASK-021 confirms what the end-to-end tests need from it.

## 5. Important flows

See the [proposal sequence](diagrams/backend-turn-sequence.puml).

**Create and correct:**
1. **Validate** the request and the recording. For a correction, look up the proposal (404) and its revision (409). Each failure returns its status in the §4.1 order, and nothing reaches the model before this step passes.
2. **Ask the model:** `propose(audio)` or `correct(audio, current note)`.
3. **Prepare the result, without storing it:**
   - **A note:** calculate remaining. If the note differs from the current one, it becomes the next revision (1 for a new proposal); if it is the same, the revision stays.
   - **A clarification:** the revision stays, and the question becomes its summary. A new proposal gets an empty revision 1, every detail «غير محدد», so the user has something to correct.
4. **Store last:** only if the request is still connected (`create`, `replace` or `set_summary`).
5. **Respond** 200 with the note and summary.

**Speak:** look up the proposal (404) and check the revision (409), then call `speak(summary)`, and return the audio or 502. Nothing changes.

**Failures:**
- **Model failure or unusable reply** in step 2: nothing is stored and the backend returns 502. The note on screen stays as it was, and the user hears the fixed 502 message.
- **Stale base:** if the base became stale during the turn, the store in step 4 raises `StaleRevision` and the backend returns 409. Nothing is stored.

## 6. Decisions

### Provider feasibility

These are the provider facts the design relies on. TASK-017 re-checks them against the documentation current at implementation.

- **Function calling:** `gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does **not** offer strict Structured Outputs, so the application validates the function arguments. These facts are from #70's feasibility note.
- **Input formats:** the model accepts WAV or MP3, not WebM, so the backend decodes the recording first ([experiment README](experiments/README.md), merged in #69).
- **Accuracy:** the native model's extraction accuracy has **never been measured**. The experiment's separate multi-model pipeline matched none of the 4 fixtures exactly: it lost names and amounts and reworded products. All 4 corrections did keep continuity ([experiment README](experiments/README.md)). That pipeline is rejected, and the native model's accuracy stays unverified until the real-provider tests run with a key.

### Spoken summary (epic open question)

The model writes the summary with each note or question. The client asks for speech only when the user taps Play, so no audio is produced that the user may not need. Speech comes from the same model, in a separate request, for the proposal's current revision. There is no second model.

**Accepted assumption:** the spoken summary may not match the note word for word. It helps the user check the note, and the note's fields stay the authority. TASK-017's real-provider tests report how close it is.

### Malformed function call (epic open question)

Invalid JSON, wrong types, an unknown function or an empty summary is a provider failure. The backend returns 502 with its human message, stores nothing and does not retry ([VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) is out of scope).

### Cancellation (architecture item 1)

The contract has no cancel operation; the backend only sees the client close the request. So `create` and `correct` store **last**, and only while `is_connected()` is still true. A request cancelled at any earlier point stores nothing.

What remains is the moment between storing and delivering the response. A cancellation there leaves a revision the client never sees. The client discards the note on Cancel and returns to Ready ([#82](https://github.com/HUMANIAM/WebAcademy/pull/82), `frontend-design.md` §4), so that revision is never shown or corrected, and it expires (below). Nothing is saved either way.

### Lifetime of temporary state (architecture item 2)

Confirm, Cancel and abandoning send nothing, so the store limits itself:
- at most 100 proposals; when full, it evicts the one changed longest ago
- each proposal expires 60 minutes after its last change

An expired or evicted proposal answers 404, as does every proposal after a backend restart.

The backend keeps no recordings. Starlette may spool a large upload to a temporary file for the duration of the request and deletes it afterwards. The decoded audio lives only in memory for the request.

### Duration on the server (architecture item 3)

The backend decodes the WebM audio with PyAV (`av` on PyPI). Duration is the number of decoded samples divided by the decoder's sample rate, measured before resampling to the model's 24 kHz WAV.

- More than 240 s is rejected; exactly 240 s is accepted ([VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)).
- The backend judges only what it receives and allows no tolerance. Keeping a recording within the limit is the client's concern (TASK-018).

**Rejected alternative:** running a system `ffmpeg` in a subprocess, as the experiment did. It needs `ffmpeg` on every host and in CI, and Bandit exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.

## 7. Verification plan

This is planned for TASK-016; nothing has run.

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, store revisions, expiry and eviction, size and duration limits, messages with their context | none |
| **Component** | `src/speech_entry/test/component/` | `ProposalService` through its public methods: create, correct, unchanged note, clarification, unusable reply, speak and its failure, stale base, cancellation | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI adapter against the real provider with the four fixtures; skipped without `OPENAI_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the three endpoints, every status in §4.1 with its message, the request rules and the 200 bodies. The existing health test moves here. | `FakeAudioModel` |

**Boundaries:**
- **Exact limits** are unit-tested on the checks themselves: 25,000,000 bytes passes and 25,000,001 fails; 240 s of decoded samples passes and one sample more fails.
- **Over-limit recordings** at system level are generated with PyAV inside the test: a WebM of about 250 s for 422, and 25,000,001 bytes for 413. Encoder padding cannot make a test flaky at that distance, and no large fixture is committed.

**Real-provider evidence** (rules carried from #70's SE-007):
- For each fixture, the report shows the actual and expected fields, every exact mismatch, the model configuration and any failure, kept apart from fake-based tests.
- Expected values never reach the model.
- A run without a key reports the accuracy as unverified, not passed.
- A payment-only correction checks that the model keeps every other detail, which is the evidence for DRAFT-003 (§4.3).
- The fixtures use the key `remain`, but the contract uses `remaining`. The scorer maps that one key and applies no other normalization.

**Configuration:** the test locations change the backend configuration and the [quality gates guide](../../../guides/quality_gates.md#test-scope-and-coverage). TASK-016 applies these with the first tests:
- pytest discovers `src` and `test` with `--import-mode=importlib`
- coverage and Bandit skip `src/**/test`
- packaging leaves out the test packages

## 8. Carried from earlier PRs

| From | Item | Where it went |
| --- | --- | --- |
| #57 | `AudioModel.respond` and `AudioInput` | §4.2, split into `propose`, `correct` and `speak` to mirror the endpoints. The read tools are dropped: the slice has no stored records to read. |
| #57 | `FakeAudioModel` (scripted, records requests) | §4.2; written in TASK-016 |
| #57 | `stated_remaining` | §4.3 |
| #57 | `ConversationSale` | `Proposal{id, revision, …}` in §4.3; `session_id` is replaced by the proposal resource and its revision |
| #57 | OpenAI notes | §6, provider feasibility |
| #57 | `pyproject` `packages.find` | §3; applied in TASK-016, leaving out test packages |
| #57 | `src/voice_entry/` and `src/adapters/audio_model/` | One `src/speech_entry/` package (§3) |
| #57 | `repo.py` | Dropped: nothing is stored durably |
| #57 | طارق حسين example | §2 |
| #57 | `Customer` and `Sale`; `TextCorrection`; `issues`; Confirm saves | Dropped or deferred: nothing is saved, correction is by voice only, and there is no `issues` list ([analysis](analysis.md#changes-and-exclusions)) |
| #62 | TC-VOICE-003-01, -03, -04 and -06 | TASK-016, reworded to the flat note. A clarification is a 200 with the revision unchanged. |
| #62 | TC-VOICE-003-02 (resume) and -05 (typed correction) | Dropped: out of the slice; the verification report lists them as unverified |
| #68 | Colocated test layout, pytest configuration, test locality | §7; the guide and configuration change in TASK-016 |
| #69 | Experiment facts: WAV/MP3 input, pipeline accuracy | §6 |
| #70 | Feasibility note | §6 |
| #70 | Component, system and real-provider scenarios | TASK-016, re-keyed from SE-001…SE-007 (not on `main`) to VOICE-001, -003, -005 and -007, DRAFT-002 and -003; the 180 s limit becomes 240 s |
| #70 | SE-007 reporting rules | §7; reported in TASK-017 |
| #70 | Typed-edit scenarios (TC-SE-003-01…04), conflicting amounts (TC-SE-003-05), the manual test page | Dropped: typed correction and amount reporting are out of the slice, and the frontend path replaces the page |

## 9. Decisions from the Contributor's review

Agreed in the review of #105 on 2026-11-30:

| Question | Answer |
| --- | --- |
| How is the API shaped? | Three endpoints on a proposal resource: create, correct, speak (§4.1). The audio model mirrors them (§4.2). |
| Is speech produced with every response? | No. Speech is a separate action the user triggers, so no audio is produced that the user may not need. `/speak` returns the audio itself. |
| What does a clarification return? | The note unchanged, with the question as its summary. The user answers with a new correction. |
| What does an unknown or expired proposal return? | 404. 409 means only a stale revision. |
| How are failures explained? | A human message in Egyptian Arabic, filled in with context, written by the backend without a model call. Malformed requests (400) and missing configuration (503) say plainly that the problem is ours. |
| Does the backend tolerate a recording slightly over 240 s? | No. It judges only what it receives; tolerance is the client's concern. |
| How does a correction change the note? | The model returns the whole note, and it replaces the last revision. |
| Must the spoken summary match the note word for word? | No. It helps the user check the note. |

**For the frontend design (TASK-018):**
- the new endpoints
- showing `detail` as it is
- one pre-voiced clip per failure status
- keeping recordings within 240 s
- speaking a clarification through `/speak`, like any summary
