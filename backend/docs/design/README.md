# Sajelly Backend — Low-Level Design

**Implementation status:** the modules exist as documented contracts; their behavior is not yet implemented.

**Decisions:**
- [One audio model understands and speaks](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)
- [The backend checks every recording before the model hears it](../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)
- [Temporary proposals in a bounded store](../../../docs/architecture/adrs/drafts/temporary-proposals.md)

## 1. Component

The `speech_entry` package realizes the [Interaction Layer](../../../docs/architecture/interaction-layer.md)'s **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules**. It offers three operations on a proposal:
- **create** a proposal from a recording
- **correct** it with another recording
- **speak** its summary on request

Requirements realized:
- [VOICE-001](../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../docs/requirements/drafts.md#draft-002--review-proposed-details): the note, its summary, and failures explained in plain language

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

Each module documents its own contracts in code.

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| [`pyproject.toml`](../../pyproject.toml) | Declares the [dependencies](#dependencies) and finds the packages under `src`. |
| [`src/app.py`](../../src/app.py) | Assembles the application, reads its configuration when it starts, and includes the speech-entry router. |
| [`src/config.py`](../../src/config.py) | Sajelly's configuration, read once from the environment; it builds the audio model settings. |
| [`src/speech_entry/route.py`](../../src/speech_entry/route.py) | The three endpoints of the [HTTP contract](#4-http-contract), the wiring of configuration, model and service, and the status for each failure. No rules. |
| [`src/speech_entry/schema.py`](../../src/speech_entry/schema.py) | What the endpoints receive and send. |
| [`src/speech_entry/messages.py`](../../src/speech_entry/messages.py) | The human message for each failure, filled in with its context. |
| [`src/speech_entry/errors.py`](../../src/speech_entry/errors.py) | Why a request could not be completed, one error per failure. |
| [`src/speech_entry/media.py`](../../src/speech_entry/media.py) | Checks a recording against the limits and decodes it. |
| [`src/speech_entry/proposal.py`](../../src/speech_entry/proposal.py) | Wraps an interpreted note in a revisioned proposal, calculates the remaining balance, and defines the bounded in-memory store. |
| [`src/speech_entry/audio_model.py`](../../src/speech_entry/audio_model.py) | Defines the audio-model interface, the provider-neutral settings an audio model is constructed with, and the `Note` it returns in an `Interpretation` or receives as context for a correction. |
| [`src/speech_entry/openai_audio_model.py`](../../src/speech_entry/openai_audio_model.py) | The audio model backed by OpenAI. |
| [`src/speech_entry/fake_audio_model.py`](../../src/speech_entry/fake_audio_model.py) | A scripted audio model for tests and for runs without a key. |
| [`src/speech_entry/service.py`](../../src/speech_entry/service.py) | Creates, corrects and speaks proposals. |

### Dependencies

The [architecture](../../../docs/architecture/README.md#external-dependencies) lists the system's external dependencies. This is where the component relies on them, and why.

| Dependency | Relied on by | Why |
| --- | --- | --- |
| OpenAI API (`gpt-audio-1.5`) | `openai_audio_model.py` | One model understands recordings and speaks summaries ([decision](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)). |
| FastAPI and Uvicorn | `app.py`, `route.py` | The backend's HTTP framework and server. |
| pydantic-settings | `config.py` | Reads and checks the configuration from the environment once, when the server starts. |
| python-multipart | `route.py` | FastAPI needs it to read `multipart/form-data`, the format recordings arrive in. |
| PyAV (`av`) | `media.py` | Decodes WebM for the model and measures the duration ([decision](../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)). |
| httpx2 | `openai_audio_model.py` | An async HTTP client for the provider, so no provider SDK is added. |

## 3. Logical structure

| View | Shows | Review question |
| --- | --- | --- |
| [Classes](diagrams/speech-entry-classes.puml) | The modules' classes and how they collaborate | Does each class own one responsibility, and does the audio model know nothing about its consumers? |
| [Sequence](diagrams/speech-entry-sequence.puml) | Create, correct and speak, with where each failure arises | Is every recording problem reported before the model is called, and is a revision stored only after the model answers? |

The Contributor renders the images.

## 4. HTTP contract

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
                "customer_name": string|null, "products": string[],
                "total": int|null, "paid": int|null, "remaining": int|null,
                "currency": "EGP" },
  "summary": string }

errors  { "detail": string }      a human message in Egyptian Arabic
```

- **`summary`** carries the model's Egyptian-Arabic reply. It can summarize an updated note and ask about a detail that is still unclear.
- **`null`** means the user did not give that detail; the client shows «غير محدد». `products` is `[]` when none were given.
- **Revision:** a new proposal starts at 1. A correction advances the revision when the note changes, including when a question accompanies the update. A reply that changes only the summary keeps the current revision.
- **Speak** reads the summary stored with the proposal's current revision; `revision` must be that revision.

| Status | When | `detail` carries |
| --- | --- | --- |
| 400 | A malformed request: no `audio`; `base_revision` or `revision` is not an integer ≥ 1 | our problem, not the user's |
| 413 | `audio` is larger than 25,000,000 bytes | the actual size and the limit |
| 415 | `audio` is not a decodable WebM recording, including an empty file | that the recording could not be heard |
| 422 | The decoded audio is longer than 240 s | the actual length and the limit |
| 404 | The proposal is not in the store: never created, pushed out by newer proposals, or lost in a restart | that the note is gone |
| 409 | `base_revision` or `revision` is not the current revision | that a newer version of the note exists |
| 502 | The provider is unreachable, returns an error, or replies in an unusable shape | what failed, and that the note did not change |

**Order:** checks run in the table's order, from 400 down to 502. Every recording problem is reported before the proposal is looked up.

**Startup:** the server reads its configuration when it starts. If the real model is selected without a `SAJELLY_AUDIO_MODEL_API_KEY`, or the model choice is unknown, it refuses to start and logs why. A misconfigured deployment is an operational failure to investigate, never an answer to a request. With `SAJELLY_AUDIO_MODEL=fake` it starts without a key.

**Messages:** `detail` is written for the person first.
- **Plain language:** short Egyptian Arabic, saying what went wrong and what to do next, filled in with the context the backend knows. No model is called for it.
- **Logs:** a separate technical English line, never shown to the user.
- **Spoken version:** the client gives each status a fixed, pre-voiced clip.

| Status | `detail` |
| --- | --- |
| 400 | «حصلت مشكلة عندنا، مش منك. جرّب تاني بعد شوية.» |
| 413 | «حجم التسجيل {size} ميجا، والحد ٢٥ ميجا. سجّل تاني وخليه أقصر.» |
| 415 | «مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.» |
| 422 | «التسجيل طوله {minutes} دقايق و{seconds} ثانية، والحد ٤ دقايق. سجّل تاني وخليه أقصر.» |
| 404 | «الملاحظة دي مبقتش موجودة. ابدأ تسجيل جديد.» |
| 409 | «في نسخة أحدث من الملاحظة دي. ابدأ تسجيل جديد.» |
| 502 | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |

## 5. Verification

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, store revisions and eviction, size and duration limits, messages with their context | none |
| **Component** | `src/speech_entry/test/component/` | `ProposalService` through its public methods: create, correct, unchanged note, clarification, unusable reply, speak and its failure, stale base | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI model against the real provider with the four [voice-entry fixtures](../../../product-backlog/data/voice_entry/audio_transcript.json), including a correction that must keep every other detail; skipped without `SAJELLY_AUDIO_MODEL_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the three endpoints, every status with its message, and the health endpoint | `FakeAudioModel` |
