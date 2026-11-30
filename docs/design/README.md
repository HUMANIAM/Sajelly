# Sajelly — Low-Level Design

This document describes how Sajelly's components are built inside the boundaries of the [architecture](../architecture/README.md). The [requirements](../requirements/system_requirements.md) own the required behavior; this design shows how the components meet it.

**Diagrams:** [speech-entry classes](diagrams/speech-entry-classes.puml) · [speech-entry sequence](diagrams/speech-entry-sequence.puml)

**Implementation status:** the speech-entry backend below is designed but not yet implemented. Every path is planned.

## 1. Speech-entry backend

The `speech_entry` package realizes the [Interaction Layer](../architecture/interaction-layer.md)'s **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules**. It offers three operations on a proposal:
- **create** a proposal from a recording
- **correct** it with another recording
- **speak** its summary on request

Requirements realized:
- [VOICE-001](../requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../requirements/drafts.md#draft-002--review-proposed-details): the note, its summary, and failures explained in plain language

The component does not:
- store anything durably, authenticate, or save on Confirm
- recover from failures
- validate amounts or report inconsistencies

Confirm and Cancel send no request.

**Example:** طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP.
1. The recording goes to `POST /proposals`. The model returns the whole note and a summary, and the backend calculates remaining 12,000 and stores revision 1.
2. The user taps Play; the client calls `/speak` for revision 1.
3. The user says «هو دفع ٤ آلاف مش ٣». The recording goes to `POST /proposals/{id}/corrections` with `base_revision` 1. The model returns the whole corrected note, and the backend recalculates remaining 11,000 and returns revision 2.

## 2. Physical structure

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| `pyproject.toml` | Runtime `av`, `httpx2` and `python-multipart`; finds packages under `src` but leaves out the test packages; the test locations from §6. |
| `src/app.py` | Includes the speech-entry router; answers a malformed request with 400 and its human message, so that 422 keeps one meaning. |
| `src/speech_entry/route.py` | The three endpoints (§3.1). Reads the request, calls the service, maps its errors to statuses. No rules. |
| `src/speech_entry/schema.py` | Request and response DTOs, and the `{detail}` error body. |
| `src/speech_entry/messages.py` | The human message for each failure, filled in with its context (§3.1). |
| `src/speech_entry/errors.py` | The service's errors, one per status (§3.4). |
| `src/speech_entry/media.py` | `validate_recording()`: size, WebM signature, decoding to WAV, duration. |
| `src/speech_entry/proposal.py` | `Note`, `Proposal`, the balance rule and `ProposalStore`: temporary, in-memory, bounded. |
| `src/speech_entry/audio_model.py` | The provider contract: the `AudioModel` protocol and its DTOs. |
| `src/speech_entry/openai_audio_model.py` | The adapter for `gpt-audio-1.5`, over HTTP with `httpx2`, without an SDK. |
| `src/speech_entry/fake_audio_model.py` | `FakeAudioModel`: scripted replies; records what it was asked. Used by tests, and by local or CI runs without a key. |
| `src/speech_entry/settings.py` | Which audio model to use, its name and voice, and the API key, from the environment. |
| `src/speech_entry/service.py` | `ProposalService`: create, correct and speak, each in order (§4). |

There is no repository module: nothing is stored durably.

## 3. Contracts

### 3.1 HTTP contract

```
/api/speech-entry
└── proposals
    └── {proposal_id}
        ├── corrections
        ├── speak
        └── confirmation   (future, not designed here)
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
- **Spoken version:** the client gives each status a fixed, pre-voiced clip.

| Status | `detail` |
| --- | --- |
| 400, 503 | «حصلت مشكلة عندنا، مش منك. جرّب تاني بعد شوية.» |
| 413 | «حجم التسجيل {size} ميجا، والحد ٢٥ ميجا. سجّل تاني وخليه أقصر.» |
| 415 | «مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.» |
| 422 | «التسجيل طوله {minutes} دقايق و{seconds} ثانية، والحد ٤ دقايق. سجّل تاني وخليه أقصر.» |
| 404 | «الملاحظة دي مبقتش موجودة، عشان عدّى عليها أكتر من ساعة أو الخدمة اتقفلت. ابدأ تسجيل جديد.» |
| 409 | «في نسخة أحدث من الملاحظة دي. ابدأ تسجيل جديد.» |
| 502 | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |

### 3.2 Provider contract (`audio_model.py`)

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
- **Unusable replies:** `AudioModelError` covers invalid JSON, wrong types, an unknown function, an amount that is not a whole, non-negative number of pounds, or an empty summary. The adapter validates the function arguments itself (§5).
- **`speak`** asks the same model to read a summary aloud, and raises `AudioModelError` when no usable audio comes back.
- **No authority:** none of the operations can save anything. The model sees only the current note, never other proposals.

**`FakeAudioModel(replies, speech=...)`:**
- **`replies`:** a sequence of `ModelReply` or `AudioModelError`. Each `propose` or `correct` call takes the next one, and returns it or raises it.
- **`speech`:** a `SpokenAudio` that every `speak` returns, or an `AudioModelError` that every `speak` raises.
- **Recording:** it keeps `requests` (the operation, `AudioInput` and current note) and `spoken` (each text).
- **Misuse:** a call after the script is used up raises `RuntimeError`. That is a test error, not a provider failure.

### 3.3 Proposal and balance (`proposal.py`)

- **`Note`:** `name`, `products`, `total`, `paid`, `stated_remaining`; the currency is always EGP.
- **`Proposal`:** `id` (a random UUID in hex), `revision`, `note`, `summary`, and `remaining`, calculated:
  - `total − paid` when both are known and `paid ≤ total` ([SALE-002](../requirements/sales.md#sale-002--financial-rules); calculated is authoritative, [SALE-003](../requirements/sales.md#sale-003--financial-consistency))
  - `null` when both are known and `paid > total`
  - the remaining the user stated, when total or paid is unknown
  - otherwise `null`
- **Amounts are taken as stated.** SALE-002's limits (zero, above 100,000, overpayment) and SALE-003's inconsistency report are not realized by this component.
- **A correction replaces the whole note.** Each model reply is a complete note and becomes the next revision; there is no merging. Keeping unrelated details unchanged ([DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft)) is therefore the model's job, and the user checks it on review. The real-provider tests are its evidence (§6).
- **`ProposalStore(capacity=100, ttl=60 min, clock=now)`:**
  - `create(note, summary)` stores revision 1.
  - `get(id)` returns the live proposal, or raises `ProposalNotFound` when it is unknown or expired.
  - `replace(id, base_revision, note, summary)` stores the next revision, or raises `StaleRevision` when the base is no longer current.
  - `set_summary(id, revision, summary)` keeps the revision but stores a clarification's question as its summary.
  - None of them awaits, so each check and its write are atomic in the single event loop.
  - When full, the store evicts the proposal changed longest ago. The injected `clock` lets tests expire a proposal without waiting.

### 3.4 Service contract (`service.py`, `errors.py`)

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
  - `fake` uses a fixed script: the طارق حسين note, then the payment correction. It is for local and CI runs.

## 4. Flows

See the [sequence diagram](diagrams/speech-entry-sequence.puml).

**Create and correct:**
1. **Validate** the request and the recording. For a correction, look up the proposal (404) and its revision (409). Each failure returns its status in the §3.1 order, and nothing reaches the model before this step passes.
2. **Ask the model:** `propose(audio)` or `correct(audio, current note)`.
3. **Prepare the result, without storing it:**
   - **A note:** calculate remaining. If the note differs from the current one, it becomes the next revision (1 for a new proposal); if it is the same, the revision stays.
   - **A clarification:** the revision stays, and the question becomes its summary. A new proposal gets an empty revision 1, every detail «غير محدد», so the user has something to correct.
4. **Store last:** only if the request is still connected (`create`, `replace` or `set_summary`).
5. **Respond** 200 with the note and summary.

**Speak:** look up the proposal (404) and check the revision (409), then call `speak(summary)`, and return the audio or 502. Nothing changes.

**Failures:**
- **Model failure or unusable reply** in step 2: nothing is stored and the backend returns 502. The note on screen stays as it was.
- **Stale base:** if the base became stale during the request, the store in step 4 raises `StaleRevision` and the backend returns 409. Nothing is stored.

## 5. Decisions

### Provider

- **Function calling:** `gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does **not** offer strict Structured Outputs, so the application validates the function arguments.
- **Input formats:** it accepts WAV or MP3, not WebM, so the backend decodes the recording first.
- **Re-checking:** these facts come from the provider's documentation and must be re-checked when the adapter is implemented.
- **Accuracy:** the model's extraction accuracy has not been measured.
- **One model:** a single audio model interprets and speaks. A separate pipeline (transcription, interpretation, speech) is rejected.

### Spoken summary

The model writes the summary with each note or question. The client asks for speech only when the user taps Play, so no audio is produced that the user may not need. Speech comes from the same model, in a separate request, for the proposal's current revision.

The spoken summary may not match the note word for word. It helps the user check the note, and the note's fields stay the authority.

### Malformed function call

Invalid JSON, wrong types, an unknown function or an empty summary is a provider failure. The backend returns 502 with its human message, stores nothing and does not retry. Failure recovery ([VOICE-006](../requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures)) is not realized by this component.

### Cancellation

The API has no cancel operation; the backend only sees the client close the request. So `create` and `correct` store **last**, and only while `is_connected()` is still true. A request cancelled at any earlier point stores nothing.

What remains is the moment between storing and delivering the response. A cancellation there leaves a revision the client never sees. A client that discards the note on Cancel never shows or corrects that revision, and it expires (below). Nothing is saved either way.

### Lifetime of temporary state

Confirm, Cancel and abandoning send nothing, so the store limits itself:
- at most 100 proposals; when full, it evicts the one changed longest ago
- each proposal expires 60 minutes after its last change

An expired or evicted proposal answers 404, as does every proposal after a backend restart.

The backend keeps no recordings. Starlette may spool a large upload to a temporary file for the duration of the request and deletes it afterwards. The decoded audio lives only in memory for the request.

### Duration on the server

The backend decodes the WebM audio with PyAV (`av` on PyPI). Duration is the number of decoded samples divided by the decoder's sample rate, measured before resampling to the model's 24 kHz WAV.

- More than 240 s is rejected; exactly 240 s is accepted ([VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information)).
- The backend judges only what it receives and allows no tolerance. Keeping a recording within the limit is the client's concern.

**Rejected alternative:** running a system `ffmpeg` in a subprocess. It needs `ffmpeg` on every host and in CI, and Bandit exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.

## 6. Verification

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, store revisions, expiry and eviction, size and duration limits, messages with their context | none |
| **Component** | `src/speech_entry/test/component/` | `ProposalService` through its public methods: create, correct, unchanged note, clarification, unusable reply, speak and its failure, stale base, cancellation | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI adapter against the real provider with the four [voice-entry fixtures](../../product-backlog/data/voice_entry/audio_transcript.json); skipped without `OPENAI_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the three endpoints, every status in §3.1 with its message, the request rules and the 200 bodies, plus the health endpoint | `FakeAudioModel` |

- **Exact limits** are unit-tested on the checks themselves: 25,000,000 bytes passes and 25,000,001 fails; 240 s of decoded samples passes and one sample more fails.
- **Over-limit recordings** at system level are generated with PyAV inside the test: a WebM of about 250 s for 422, and 25,000,001 bytes for 413. No large fixture is committed.
- **DRAFT-003 evidence:** a real-provider correction that changes only the payment checks that the model keeps every other detail.
- **Configuration:** pytest discovers `src` and `test` with `--import-mode=importlib`; coverage and Bandit skip `src/**/test`; packaging leaves out the test packages.
