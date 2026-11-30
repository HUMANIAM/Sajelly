# Sajelly — Interaction Layer Backend Design

**Task:** [TASK-015](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-015-backend-design.md)  
**Inputs:** [Intent](intent.md) · [Analysis](analysis.md#applicable-requirements) · [Architecture](../../../../docs/architecture/interaction-layer.md) · [Architecture review](architecture.md#open-items)  
**Diagrams:** [classes](diagrams/backend-classes.puml) · [turn sequence](diagrams/backend-turn-sequence.puml). The Contributor renders the images.

Nothing here is implemented yet. Every path below is **planned**.

## 1. Goal and scope

The backend realizes the architecture's **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules** for one interaction:

**receive a recording → validate it → interpret it with the audio model → prepare the note and its spoken summary → store the new revision → return them**

It covers:
- [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details): the note and its summary

It does **not**:
- store anything durably, authenticate, or save on Confirm
- recover from failures
- validate amounts or report inconsistencies ([analysis](analysis.md#changes-and-exclusions))

Confirm and Cancel send no request.

## 2. Worked example

طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP (fixture `speech_001`).

1. The user sends the recording with no `proposal_id`.
2. The backend checks it is a WebM recording of at most 25,000,000 bytes and at most 240 s, and decodes it to WAV.
3. The audio model calls `update_note` with name, products, total and paid.
4. The backend prepares revision 1, calculates remaining 12,000, writes the summary text, and the same model speaks it.
5. The request is still open, so the backend stores revision 1 and returns it.
6. The user taps **تصحيح** and says «هو دفع ٤ آلاف مش ٣», sending the proposal's id and revision 1.
7. The model calls `update_note` with only `paid: 4000`. The backend keeps every other field, recalculates remaining 11,000, and returns revision 2 with a new summary.

## 3. Physical structure

All planned. One feature package, named after the route. It replaces #57's split between `src/voice_entry/` and `src/adapters/audio_model/`: the slice has one feature, so its provider adapter lives with it.

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| `pyproject.toml` | Existing. Adds runtime `av`, `httpx2` and `python-multipart`; finds packages under `src` but leaves out the test packages; test locations from §7. |
| `src/app.py` | Existing. Includes the speech-entry router; answers malformed form data with 400, so that 422 keeps one meaning. |
| `src/speech_entry/route.py` | `POST /api/speech-entry/turns`. Reads the form, calls the service, maps its errors to statuses (§4.1). No rules. |
| `src/speech_entry/schema.py` | Response DTOs: `TurnResponse`, `ProposalOut`, `SummaryAudio`, and the `{detail}` error body. |
| `src/speech_entry/errors.py` | The service's errors, one per status (§4.4). |
| `src/speech_entry/media.py` | `validate_recording()`: size, WebM signature, decoding to WAV, duration. |
| `src/speech_entry/proposal.py` | `Note`, `Proposal`, the balance and merge rules, and `ProposalStore`: temporary, in-memory, bounded. |
| `src/speech_entry/summary.py` | `summary_text(proposal)`: the Arabic readback, with «غير محدد» for a missing detail. |
| `src/speech_entry/audio_model.py` | The provider contract: the `AudioModel` protocol and its DTOs. |
| `src/speech_entry/openai_audio_model.py` | The adapter for `gpt-audio-1.5`, over HTTP with `httpx2`, without an SDK. |
| `src/speech_entry/fake_audio_model.py` | `FakeAudioModel`: scripted replies; records what it was asked. Used by tests, and by local or CI runs without a key. |
| `src/speech_entry/settings.py` | Which audio model to use, its name and voice, and the API key, from the environment. |
| `src/speech_entry/service.py` | `SpeechTurnService.submit_turn()`: the turn's steps, in order (§5). |

Tests sit beside the package (§7). There is no `repo.py`: nothing is stored durably.

## 4. Contracts

### 4.1 HTTP contract

This design owns the contract; the frontend design references this section. It starts from the one agreed with the Contributor on 2026-11-27 (#82, `frontend-design.md` §3). The route, form fields, 200 body and client results are unchanged. **Three meanings go beyond the agreed text** and await the Contributor ([§9](#9-open-questions)):
- 409 also covers an unknown or expired `proposal_id`.
- A 200 can carry a clarification question instead of a summary, with the revision unchanged.
- 400 and 503 fall under "any other status".

```
POST /api/speech-entry/turns                      multipart/form-data
  audio          WebM recording (required)
  proposal_id    correction only
  base_revision  correction only (integer ≥ 1); sent together with proposal_id

200 { "proposal": { "id": string, "revision": int,
                    "name": string|null, "products": string[],
                    "total": int|null, "paid": int|null, "remaining": int|null,
                    "currency": "EGP" },
      "reply_text": string,
      "summary_audio": { "mime": string, "base64": string } | null,
      "summary_error": string|null }
errors  { "detail": string }
```

| Status | When | Client result |
| --- | --- | --- |
| 200 | A new proposal, a correction, or a clarification | the note and its summary |
| 400 | `audio` is missing; only one of `proposal_id` and `base_revision` is sent; `base_revision` is not an integer ≥ 1 | failed ("any other status") |
| 413 | `audio` is larger than 25,000,000 bytes | rejected: size |
| 415 | `audio` is not a decodable WebM recording, including an empty file | rejected: format |
| 422 | The decoded audio is longer than 240 s | rejected: duration |
| 409 | `proposal_id` is unknown or expired, or `base_revision` is not the current revision | failed |
| 503 | The real model is selected but has no API key | failed ("any other status") |
| 502 | The provider is unreachable, returns an error, or returns a malformed reply | failed |

- **Order:** checks run in the table's order, from 400 down to 502. Every recording problem is reported before the proposal is looked up. Starlette receives the whole form before the size check runs.
- **`detail`:** a short English explanation for logs. It is not part of the contract: the client writes its own messages, and tests assert the status and a non-empty `detail`.
- **Revision:** a new proposal starts at 1. A correction that changes the note adds 1. A clarification, or an update that changes nothing, keeps the current revision.
- **`reply_text`:** the text Play speaks. For a note it is `summary_text()` of the returned revision; for a clarification it is the model's question.
- **`summary_audio`:** MP3 (`audio/mpeg`), base64. When it is `null`, `summary_error` is `"speech_failed"` (`speak` failed) or `"no_audio"` (a clarification arrived without audio). The note is still returned.

### 4.2 Provider contract (`audio_model.py`)

```python
@dataclass(frozen=True)
class AudioInput:          # decoded recording: WAV, mono, 24 kHz, 16-bit
    wav: bytes

@dataclass(frozen=True)
class NoteUpdate:          # arguments of the update_note function call
    name: str | None = None
    products: list[str] | None = None
    total: int | None = None
    paid: int | None = None
    stated_remaining: int | None = None

@dataclass(frozen=True)
class SpokenAudio:
    mime: str
    data: bytes

@dataclass(frozen=True)
class Clarification:       # the model answered without calling update_note
    text: str
    audio: SpokenAudio | None

class AudioModelError(Exception): ...   # unreachable, error status or malformed reply

class AudioModel(Protocol):
    async def respond(self, audio: AudioInput, current: Note | None) -> NoteUpdate | Clarification: ...
    async def speak(self, text: str) -> SpokenAudio: ...
```

- **`respond` raises `AudioModelError`** for an unreachable provider, an error status, or a reply that is neither a valid `update_note` call nor a non-empty answer.
- **Arguments:** the adapter validates the function arguments itself (§6). An amount that is not a whole, non-negative number of pounds is malformed.
- **`speak`** asks the same model to read `text` aloud. It raises `AudioModelError` when no usable audio comes back.
- **No authority:** neither operation can save anything. The model sees only the current note, never other proposals.

**`FakeAudioModel(replies, speech=...)`:**
- **`replies`:** a sequence of `NoteUpdate`, `Clarification` or `AudioModelError`. Each `respond` call takes the next one and returns it, or raises it if it is an error.
- **`speech`:** a `SpokenAudio` that every `speak` returns, or an `AudioModelError` that every `speak` raises.
- **Recording:** it keeps `requests` (each `(AudioInput, Note | None)`) and `spoken` (each text), so tests can assert what reached the model.
- **Misuse:** a `respond` call after the script is used up raises `RuntimeError`. That is a test error, not a provider failure.

### 4.3 Proposal and balance (`proposal.py`)

- **`Note`:** `name`, `products`, `total`, `paid`, `stated_remaining`; the currency is always EGP.
- **`Proposal`:** `id` (a random UUID in hex), `revision`, `note`, and `remaining`, calculated:
  - `total − paid` when both are known and `paid ≤ total` ([SALE-002](../../../../docs/requirements/sales.md#sale-002--financial-rules); calculated is authoritative, [SALE-003](../../../../docs/requirements/sales.md#sale-003--financial-consistency))
  - `null` when both are known and `paid > total`
  - the remaining the user stated, when total or paid is unknown
  - otherwise `null`
- **Amounts are taken as stated.** SALE-002's limits (zero, above 100,000, overpayment) and SALE-003's inconsistency report belong to the deferred issues list ([analysis](analysis.md#changes-and-exclusions)), so this slice does not realize them.
- **Merging a correction ([DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)):** a field present in `NoteUpdate` with a value replaces the current one; an absent or `null` field keeps it. So a scalar field the model leaves out cannot change.
- **The `products` exception:** a new list replaces the whole list. A correction to one product therefore relies on the model returning the others unchanged. This is an assumption about the model; a real-provider scenario that corrects one of several products checks it (§7).
- **`ProposalStore(capacity=100, ttl=60 min, clock=now)`:**
  - `create(note)` stores revision 1.
  - `current(id)` returns the live proposal or raises `StaleProposal` when it is unknown or expired.
  - `commit(id, base_revision, note)` stores the next revision, or raises `StaleProposal` when the base is no longer current.
  - None of them awaits, so each check and its write are atomic in the single event loop.
  - When full, the store evicts the proposal changed longest ago.
  - The injected `clock` lets tests expire a proposal without waiting.

### 4.4 Service contract (`service.py`, `errors.py`)

```python
class SpeechTurnService:
    def __init__(self, model: AudioModel, store: ProposalStore) -> None: ...
    async def submit_turn(
        self,
        recording: bytes,
        target: CorrectionTarget | None,          # proposal_id + base_revision
        is_connected: Callable[[], Awaitable[bool]],
    ) -> TurnResult: ...                         # proposal, reply_text, summary_audio, summary_error
```

| Error (`errors.py`) | Status |
| --- | --- |
| `RecordingTooLarge` | 413 |
| `UnsupportedRecording` | 415 |
| `RecordingTooLong` | 422 |
| `StaleProposal` | 409 |
| `AudioModelNotConfigured` | 503 |
| `AudioModelError` | 502 |

- **Route:** it builds the service through a FastAPI dependency and passes `request.is_disconnected`, negated, as `is_connected`.
- **Tests:** system tests override that dependency with a `FakeAudioModel`; component tests construct the service directly.
- **Choosing the model** (`settings.py`):
  - `SAJELLY_AUDIO_MODEL` is `openai` (the default) or `fake`.
  - `openai` needs `OPENAI_API_KEY`. Without it, the provider step raises `AudioModelNotConfigured`.
  - `SAJELLY_OPENAI_MODEL` defaults to `gpt-audio-1.5` and `SAJELLY_OPENAI_VOICE` to `coral`.
  - `fake` uses a fixed script: the طارق حسين note, then the payment correction. This is for local and CI runs; TASK-021 confirms what the end-to-end tests need from it.

## 5. Important flows

See the [turn sequence](diagrams/backend-turn-sequence.puml).

1. **Validate** the form and the recording. For a correction, look up the current proposal. Each failure returns its status in the §4.1 order, and nothing reaches the provider before this step passes.
2. **Interpret:** `respond(audio, current note)`.
3. **Prepare the result, without storing it:**
   - **`NoteUpdate`:** merge it and calculate remaining. If the note changed, the result is the next revision (1 for a first recording). If nothing changed, it is the current revision.
   - **`Clarification`:** a correction keeps the current revision. A first recording gets an empty revision 1, with every detail «غير محدد», so the user has something to correct.
4. **Speak:**
   - For a note, call `speak(summary_text(result))`.
   - A clarification already carries its own audio.
   - Missing audio sets `summary_error` (§4.1).
5. **Store last:** only if the request is still connected, and only when there is a new revision (`create` or `commit`).
6. **Respond** 200.

**Failures:**
- **Provider failure or malformed reply** in step 2: nothing is stored and the backend returns 502. The user hears nothing; the client shows its failure message, and the previous note stays as it was.
- **Stale base:** if the base became stale during the turn, the store in step 5 raises `StaleProposal` and the backend returns 409. Nothing is stored.

## 6. Decisions

### Provider feasibility

These are the provider facts the design relies on. TASK-017 re-checks them against the documentation current at implementation.

- **Function calling:** `gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does **not** offer strict Structured Outputs, so the application validates the function arguments. These facts are from #70's feasibility note.
- **Input formats:** the model accepts WAV or MP3, not WebM, so the backend decodes the recording first ([experiment README](experiments/README.md), merged in #69).
- **Accuracy:** the native model's extraction accuracy has **never been measured**. The experiment's separate multi-model pipeline matched none of the 4 fixtures exactly: it lost names and amounts and reworded products. All 4 corrections did keep continuity ([experiment README](experiments/README.md)). That pipeline is rejected, and the native model's accuracy stays unverified until the real-provider tests run with a key.

### Spoken summary (epic open question)

The backend writes the summary text from the prepared revision, and the same audio model speaks it in a second request. There is no second model. The note and the summary describe the same revision ([architecture](../../../../docs/architecture/interaction-layer.md#component-interactions)), and `reply_text` is always the exact text.

**Assumption:** the model reads that text faithfully. A conversational model may still paraphrase it. TASK-017's real-provider tests compare the transcript the provider returns with `reply_text` and report any mismatch. Until they run, the faithfulness of the spoken numbers is unverified.

### Malformed function call (epic open question)

Invalid JSON, wrong types, an unknown function or an empty reply is a provider failure: 502, nothing stored, no retry ([VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) is out of scope). The user hears nothing from that turn, and the client explains the failure.

### Cancellation (architecture item 1)

The contract has no cancel operation; the backend only sees the client close the request. So the service stores a new revision **last**, after both provider calls, and only while `is_connected()` is still true. That rule covers a first recording as well as a correction. A turn cancelled at any earlier point stores nothing.

What remains is the moment between storing and delivering the response. A cancellation there leaves a revision the client never sees. The client discards the note on Cancel and returns to Ready ([#82](https://github.com/HUMANIAM/WebAcademy/pull/82), `frontend-design.md` §4), so that revision is never shown or corrected, and it expires (below). Nothing is saved either way.

### Lifetime of temporary state (architecture item 2)

Confirm, Cancel and abandoning send nothing, so the store limits itself:
- at most 100 proposals; when full, it evicts the one changed longest ago
- each proposal expires 60 minutes after its last change

An expired or evicted proposal answers 409, as does every proposal after a backend restart.

The backend keeps no recordings. Starlette may spool a large upload to a temporary file for the duration of the request and deletes it afterwards. The decoded audio lives only in memory for the turn.

### Duration on the server (architecture item 3)

The backend decodes the WebM audio with PyAV (`av` on PyPI). Duration is the number of decoded samples divided by the decoder's sample rate, measured before resampling to the model's 24 kHz WAV.

- More than 240 s is rejected; exactly 240 s is accepted ([VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)).
- There is no tolerance. The client must keep captured audio within 240 s. This is routed to the frontend design (TASK-018), because #82 assumed a tolerance.

**Rejected alternative:** running a system `ffmpeg` in a subprocess, as the experiment did. It needs `ffmpeg` on every host and in CI, and Bandit exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.

## 7. Verification plan

This is planned for TASK-016; nothing has run.

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, merge, `summary_text`, store revisions, expiry and eviction, size and duration limits | none |
| **Component** | `src/speech_entry/test/component/` | `SpeechTurnService.submit_turn` through its public method: update, correction, unchanged update, clarification, malformed reply, speech failure, stale base, cancellation | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI adapter against the real provider with the four fixtures; skipped without `OPENAI_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: every status in §4.1, the form rules and the 200 body. The existing health test moves here. | `FakeAudioModel` |

**Boundaries:**
- **Exact limits** are unit-tested on the checks themselves: 25,000,000 bytes passes and 25,000,001 fails; 240 s of decoded samples passes and one sample more fails.
- **Over-limit recordings** at system level are generated with PyAV inside the test: a WebM of about 250 s for 422, and 25,000,001 bytes for 413. Encoder padding cannot make a test flaky at that distance, and no large fixture is committed.

**Real-provider evidence** (rules carried from #70's SE-007):
- For each fixture, the report shows the actual and expected fields, every exact mismatch, the model configuration and any failure, kept apart from fake-based tests.
- Expected values never reach the model.
- A run without a key reports the accuracy as unverified, not passed.
- A correction scenario changes one product out of several, which checks the `products` assumption (§4.3).
- The fixtures use the key `remain`, but the contract uses `remaining`. The scorer maps that one key and applies no other normalization.

**Configuration:** the test locations change the backend configuration and the [quality gates guide](../../../guides/quality_gates.md#test-scope-and-coverage). TASK-016 applies these with the first tests:
- pytest discovers `src` and `test` with `--import-mode=importlib`
- coverage and Bandit skip `src/**/test`
- packaging leaves out the test packages

## 8. Carried from earlier PRs

| From | Item | Where it went |
| --- | --- | --- |
| #57 | `AudioModel.respond` and `AudioInput` | §4.2, reshaped for one recording plus the current note. The read tools are dropped: the slice has no stored records to read. |
| #57 | `FakeAudioModel` (scripted, records requests) | §4.2; written in TASK-016 |
| #57 | `stated_remaining` | §4.3 |
| #57 | `ConversationSale` | `Proposal{id, revision, …}` in §4.3; `session_id` is replaced by `proposal_id` + `base_revision` |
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

## 9. Open questions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| The agreed contract says 409 means a stale `base_revision`. May it also mean an unknown or expired `proposal_id`? The client result, failed, is the same. | Contributor (contract owner) | |
| The agreed contract has no clarification. May a 200 carry the model's question in `reply_text`, with the revision unchanged, when a correction is ambiguous ([VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing))? Play would then speak the question, not a summary. | Contributor (contract owner) | |
| Are 400 (malformed form) and 503 (no API key) acceptable as "any other status → failed"? | Contributor (contract owner) | |
| May the client stop capture a little before 240 s, so that the decoded audio never exceeds the limit? | Designer (TASK-018) | |
