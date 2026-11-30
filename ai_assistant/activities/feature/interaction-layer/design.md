# Sajelly — Interaction Layer Backend Design

**Task:** [TASK-015](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-015-backend-design.md)  
**Inputs:** [Intent](intent.md) · [Analysis](analysis.md#applicable-requirements) · [Architecture](../../../../docs/architecture/interaction-layer.md) · [Architecture review](architecture.md#open-items)  
**Diagrams:** [classes](diagrams/backend-classes.puml) · [turn sequence](diagrams/backend-turn-sequence.puml). The Contributor renders the images.

Nothing here is implemented yet. Every path below is **planned**.

## 1. Goal and scope

The backend realizes the architecture's **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules** for one interaction:

**receive a recording → validate it → interpret it with the audio model → update the proposal → return the note with a spoken summary**

It covers [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer) (one customer), [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft) (spoken correction), the recording rules of [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information), and the backend side of [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details) (the note and its summary).

It does **not** store anything durably, authenticate, save on Confirm or recover from failures ([analysis](analysis.md#changes-and-exclusions)). Confirm and Cancel send no request.

## 2. Worked example

طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP (fixture `speech_001`).

1. The user sends the recording with no `proposal_id`.
2. The backend checks it is WebM, at most 25,000,000 bytes and at most 240 s, and decodes it to WAV.
3. The audio model calls `update_note` with name, products, total and paid.
4. The backend creates proposal revision 1 and calculates remaining 12,000.
5. It writes the summary text from that revision, and the same model speaks it.
6. The user taps **تصحيح** and says «هو دفع ٤ آلاف مش ٣», sending the proposal's id and revision 1.
7. The model calls `update_note` with only `paid: 4000`. The backend keeps every other field, recalculates remaining 11,000, and returns revision 2 with a new summary.

## 3. Physical structure

All planned. One feature package, named after the route:

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| `src/app.py` | Existing. Includes the speech-entry router; answers malformed form data with 400 so that 422 keeps one meaning. |
| `src/speech_entry/route.py` | `POST /api/speech-entry/turns`. Reads the form, calls the service, maps its errors to statuses. No rules. |
| `src/speech_entry/schema.py` | Response DTOs: `TurnResponse`, `ProposalOut`, `SummaryAudio`, and the `{detail}` error body. |
| `src/speech_entry/media.py` | `validate_recording()`: size, WebM signature, decoding to WAV and the 240 s duration check. |
| `src/speech_entry/proposal.py` | `Note`, `Proposal`, the balance rule and `ProposalStore`: temporary, in-memory, bounded. |
| `src/speech_entry/summary.py` | `summary_text(proposal)`: the Arabic readback, with «غير محدد» for a missing detail. |
| `src/speech_entry/audio_model.py` | The provider contract: `AudioModel` protocol and its DTOs. |
| `src/speech_entry/openai_audio_model.py` | The OpenAI adapter for `gpt-audio-1.5`. |
| `src/speech_entry/fake_audio_model.py` | `FakeAudioModel`: scripted replies, records its requests. Used by tests and by local or CI runs without a key. |
| `src/speech_entry/settings.py` | Which audio model to use, its name and voice, and the API key, read from the environment. |
| `src/speech_entry/service.py` | `SpeechTurnService.submit_turn()`: the turn's steps, in order (§5). |

Tests sit beside the package (§7).

## 4. Contracts

### 4.1 HTTP contract

This design owns the contract. It is the one agreed with the Contributor on 2026-11-27 (#82, `frontend-design.md` §3), unchanged; the frontend design references this section.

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

| Status | When | Client result (agreed) |
| --- | --- | --- |
| 200 | A new proposal, an applied correction, or a clarification with the proposal unchanged | the note and its summary |
| 415 | The audio is not a decodable WebM recording, including an empty file | rejected: format |
| 413 | The audio is larger than 25,000,000 bytes | rejected: size |
| 422 | The decoded audio is longer than 240 s | rejected: duration |
| 409 | `proposal_id` is unknown or expired, or `base_revision` is not the current revision | failed |
| 502 | The provider is unreachable, returns an error, or returns a malformed reply | failed |
| 400, 503 | Malformed form data; the provider is not configured | failed ("any other status") |

- **Revision:** a new proposal starts at 1. Each applied correction adds 1. A clarification returns the current revision unchanged.
- **`reply_text`:** the text Play speaks. For an applied update it is `summary_text()` of the returned revision; for a clarification it is the model's question.
- **`summary_audio`:** MP3 (`audio/mpeg`), base64. When speech fails, it is `null` and `summary_error` says why; the note is still returned.
- **Checks run in a fixed order**, so the cheapest rejection wins: form (400) → size (413) → WebM signature (415) → correction target (409) → decoding and duration (415, 422) → provider (502).

### 4.2 Provider contract (`audio_model.py`)

```python
class NoteUpdate:          # arguments of the update_note function call
    name: str | None; products: list[str] | None
    total: int | None; paid: int | None; stated_remaining: int | None

class Clarification:       # the model answered without calling update_note
    text: str; audio: SpokenAudio | None

class SpokenAudio:
    mime: str; data: bytes

class AudioModel(Protocol):
    async def respond(self, audio: AudioInput, current: Note | None) -> NoteUpdate | Clarification: ...
    async def speak(self, text: str) -> SpokenAudio: ...
```

- `AudioInput` is decoded WAV bytes (mono, 24 kHz, 16-bit).
- `respond` raises `AudioModelError` for an unreachable provider, an error status, or a reply that is neither a valid `update_note` call nor a non-empty answer.
- The adapter validates the function arguments itself (§6). Whole pounds only; a negative amount is malformed.
- Neither operation can save anything. The model sees only the current note, never other proposals.

### 4.3 Proposal and balance (`proposal.py`)

- **`Note`:** `name`, `products`, `total`, `paid`, `stated_remaining`; currency is always EGP.
- **`Proposal`:** `id` (random UUID hex), `revision`, `note`, and `remaining`, calculated:
  - `total − paid` when both are known and `paid ≤ total` ([SALE-002](../../../../docs/requirements/sales.md#sale-002--financial-rules); calculated is authoritative, [SALE-003](../../../../docs/requirements/sales.md#sale-003--financial-consistency))
  - otherwise the remaining the user stated, if any
  - otherwise `null`
- **Merging a correction ([DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)):** a field present in `NoteUpdate` with a value replaces the current one; an absent or `null` field keeps it. A new `products` list replaces the whole list. So unrelated fields cannot change, whatever the model repeats.
- **`ProposalStore`:** `create(note)`, `current(id)`, `commit(id, base_revision, note)`. `commit` raises `StaleProposal` when the base is no longer current. It runs without awaiting, so check and write are atomic in the single event loop.

## 5. Important flows

See the [turn sequence](diagrams/backend-turn-sequence.puml).

1. **Validate** the form and the recording (§4.1 order). Nothing reaches the provider before this passes.
2. **Interpret:** `respond(audio, current note)`.
3. **On `NoteUpdate`:** merge, calculate remaining, then commit (new proposal, or revision + 1).
4. **On `Clarification`:** commit nothing for a correction. A first recording still gets a proposal (revision 1, every detail «غير محدد»), so the user has something to correct.
5. **Speak:** for an update, `speak(summary_text(revision))`. A failure leaves `summary_audio` null with `summary_error`; the committed revision stands.
6. **Respond** 200.

**Failures:**
- A provider failure or malformed reply in step 2 commits nothing and returns 502. The user hears nothing; the client shows its failure message, and the previous note stays as it was.
- A stale base in step 3 returns 409 and commits nothing.

## 6. Decisions

### Provider feasibility

These are facts the design depends on. They were recorded by #70 from OpenAI's documentation; TASK-017 re-checks them against the documentation current at implementation.

- `gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does **not** offer strict Structured Outputs, so the application validates the function arguments.
- It accepts WAV or MP3 input, not WebM, so the backend decodes the recording first.
- The native model's extraction accuracy has **never been measured**. The experiment's separate multi-model pipeline matched 0 of the 4 fixtures exactly (it lost names and amounts and reworded products), although all 4 corrections kept continuity. That pipeline is rejected; the native model's accuracy stays unverified until the real-provider tests run with a key.

### Spoken summary (epic open question)

The backend writes the summary text from the committed revision, and the same audio model speaks it in a second request. The structured note and the summary therefore always describe the same revision ([architecture](../../../../docs/architecture/interaction-layer.md#component-interactions)), and a model's paraphrase cannot change a number. There is no second model.

### Malformed function call (epic open question)

Invalid JSON, wrong types, an unknown function or an empty reply is a provider failure: 502, nothing committed, no retry ([VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) is out of scope). The user hears nothing from that turn, and the client explains the failure.

### Cancellation (architecture item 1)

The contract has no cancel operation; the backend only sees the client close the request. After the model returns, the service asks whether the request is still connected and commits only if it is. A cancelled turn therefore changes nothing in almost every case.

One narrow window remains: the client cancels after the commit but before the response arrives. The server is then one revision ahead, and the client's next correction gets 409. The note on screen is unchanged and nothing is saved, so the user can still Confirm or record again. This is accepted for the slice; a recovery path belongs to VOICE-006.

### Lifetime of temporary state (architecture item 2)

Confirm, Cancel and abandoning send nothing, so the store limits itself:
- at most 100 proposals
- each expires 60 minutes after its last change

An expired or evicted proposal answers 409, as does any proposal after a backend restart. Recordings are never written to disk; they live only for the request.

### Duration on the server (architecture item 3)

The backend decodes the WebM audio with PyAV (`av` on PyPI) into the WAV that the model needs, and measures duration from the decoded samples. More than 240.0 s is rejected; exactly 240 s is accepted ([VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)). There is no tolerance. The client must keep captured audio within 240 s; this is routed to the frontend design (TASK-018), because #82 assumed a tolerance.

**Rejected alternative:** running a system `ffmpeg` in a subprocess, as the experiment did. It needs `ffmpeg` installed on every host and in CI, and Bandit exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.

## 7. Verification plan

Planned for TASK-016; nothing has run.

| Level | Location | Verifies | Provider |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule: the balance, merging a correction, `summary_text`, the store's revision and expiry, media limits | none |
| **Component** | `src/speech_entry/test/component/` | `SpeechTurnService` through its public method: update, correction, clarification, malformed reply, speech failure, stale base, cancellation | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI adapter against the real provider with the four fixtures, scored as described below; skipped without `OPENAI_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: statuses, form rules and the 200 body, plus the existing health test (moved here) | `FakeAudioModel` |

- **Carried scenarios:** TC-VOICE-003-01, -03, -04 and -06 from #62, reworded to the flat note; component and system scenarios from #70, re-keyed to 240 s and 25,000,000 bytes.
- **Boundary recordings:** a 240.0 s and a 240.5 s WebM are generated with PyAV inside the test, so no large fixture is committed.
- **Real-provider evidence:** the report shows actual and expected fields for each fixture, every exact mismatch, the model configuration and any failure. It keeps these results apart from fake-based tests. Expected values never reach the model. A run without a key reports the accuracy as unverified, not passed. These rules come from #70's SE-007.
- **Fixture key:** fixtures say `remain`; the contract says `remaining`. The scorer maps that one key and applies no other normalization.

Test locations change the backend's configuration and the [quality gates guide](../../../guides/quality_gates.md#test-scope-and-coverage):
- pytest discovers `src` and `test` with `--import-mode=importlib`
- coverage and Bandit skip `src/**/test`
- packaging excludes test packages

TASK-016 applies these with the first tests.

## 8. Carried from earlier PRs

| From | Item | Where it went |
| --- | --- | --- |
| #57 | `AudioModel.respond` protocol and `AudioInput` | §4.2, reshaped for one recording plus the current note; read tools dropped, because the slice has no stored records to read |
| #57 | `FakeAudioModel` (scripted, records requests) | §3; written in TASK-016 |
| #57 | `stated_remaining` | §4.3 |
| #57 | `ConversationSale` | `Proposal{id, revision, …}` in §4.3; `session_id` replaced by `proposal_id` + `base_revision` |
| #57 | OpenAI notes | §6, provider feasibility |
| #57 | `pyproject` `packages.find` | TASK-016, together with excluding test packages |
| #57 | طارق حسين example | §2 |
| #57 | `Customer` and `Sale`; `TextCorrection`; `issues`; Confirm saves | Deferred or dropped: nothing is saved, correction is by voice only, and there is no `issues` list ([analysis](analysis.md#changes-and-exclusions)) |
| #68 | Colocated test layout, pytest configuration, test locality | §7; the guide and configuration change in TASK-016 |
| #70 | Feasibility note | §6 |
| #70 | Component, system and real-provider scenarios; SE-007 reporting | §7; written in TASK-016, reported in TASK-017 |

## 9. Open questions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| Are 400 (malformed form) and 503 (provider not configured) acceptable as "any other status → failed"? | Contributor (contract owner) | |
| May the client stop capture a little before 240 s so the decoded audio never exceeds it? | Designer (TASK-018) | |
