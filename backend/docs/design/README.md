# Sajelly Backend — Low-Level Design

**Implementation status:** the modules exist as documented contracts; their behavior is not yet implemented.

**Decisions:**
- [One audio model understands and speaks](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)
- [The backend checks every recording before the model hears it](../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)
- [Temporary proposals in a bounded store](../../../docs/architecture/adrs/drafts/temporary-proposals.md)

## 1. Component

The `speech_entry` package realizes the [Interaction Layer](../../../docs/architecture/interaction-layer.md)'s **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules**. It runs a voice interaction session that drafts a sale, through three operations:
- **start** the session with a recording
- **correct** the draft with another recording
- **speak** the model's reply on request

The session is a list of turns: each keeps the user's recording, its language and the audio model's answer, and every turn is the session's next revision. The draft under review is the latest answer's draft; on confirmation it is copied to the ledger (its own slice).

Requirements realized:
- [VOICE-001](../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../docs/requirements/drafts.md#draft-002--review-proposed-details): the note, its summary, and failures with a code the client maps and an explanation in the user's language

The component does not:
- store anything durably, authenticate, or save on Confirm
- recover from failures
- validate amounts or report inconsistencies

Confirm, in this slice, sends no request. Cancel names the correction by its session and revision, so a cancelled correction leaves no turn ([decision](../../../docs/architecture/adrs/drafts/temporary-proposals.md)).

**Language and currency:** each recording names the language it is spoken in, so the user can switch languages mid-conversation. The currency is given with the first recording and stays the same for the whole draft. The first release supports Egyptian Arabic (`ar-EG`) and Egyptian pounds (`EGP`), listed in [`schema.py`](../../src/speech_entry/schema.py); the rest of the component takes them as values.

**Example:** طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP.
1. The recording goes to `POST /voice-interaction/draft` with `language` `ar-EG` and `currency` `EGP`. The model returns the whole note and a summary, and the backend calculates remaining 12,000 and stores revision 1.
2. The user taps Play; the client calls `/speak` for revision 1.
3. The user says «هو دفع ٤ آلاف مش ٣». The recording goes to `POST /voice-interaction/draft/correction` with the session's id, `revision` 1 and `language` `ar-EG`. The model returns the whole corrected note, and the backend recalculates remaining 11,000 and returns revision 2.

## 2. Physical structure

Each module documents its own contracts in code.

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| [`pyproject.toml`](../../pyproject.toml) | Declares the [dependencies](#dependencies) and finds the packages under `src`. |
| [`src/app.py`](../../src/app.py) | Assembles the application, reads its configuration when it starts, and includes the speech-entry router. |
| [`src/config.py`](../../src/config.py) | Sajelly's configuration, read once from the environment; it builds the audio model settings. |
| [`src/speech_entry/route.py`](../../src/speech_entry/route.py) | The endpoints of the [HTTP contract](#4-http-contract), the wiring of configuration, model and service, and the status for each failure. No rules. |
| [`src/speech_entry/schema.py`](../../src/speech_entry/schema.py) | What the endpoints receive and send, and the supported languages and currencies. |
| [`src/speech_entry/media.py`](../../src/speech_entry/media.py) | Checks a recording against the limits and decodes it, and defines the error for each refused recording. |
| [`src/speech_entry/sale_model.py`](../../src/speech_entry/sale_model.py) | The customer and sale drafts, with the balance rule, and the confirmed ledger records. |
| [`src/speech_entry/voice_interaction_model.py`](../../src/speech_entry/voice_interaction_model.py) | The voice interaction session and its turns, the audio model's answer (`TurnAnswer`) and the draft it carries (`SaleNoteDraft`), with the constraints the database enforces. |
| [`src/speech_entry/voice_interaction_store.py`](../../src/speech_entry/voice_interaction_store.py) | Keeps the sessions in a bounded in-memory SQLite database: open, add a turn, get the latest, cancel a correction; with its errors. |
| [`src/speech_entry/audio_model.py`](../../src/speech_entry/audio_model.py) | Defines the audio-model interface, the provider-neutral settings an audio model is constructed with, and the `Note` it returns in an `Interpretation` or receives as context for a correction. |
| [`src/speech_entry/openai_audio_model.py`](../../src/speech_entry/openai_audio_model.py) | The audio model backed by OpenAI. |
| [`src/speech_entry/fake_audio_model.py`](../../src/speech_entry/fake_audio_model.py) | A scripted audio model for tests and for runs without a key. |
| [`src/speech_entry/service.py`](../../src/speech_entry/service.py) | Starts, corrects and speaks sale drafts through a voice interaction session. |

### Dependencies

The [architecture](../../../docs/architecture/README.md#external-dependencies) lists the system's external dependencies. This is where the component relies on them, and why.

| Dependency | Relied on by | Why |
| --- | --- | --- |
| OpenAI API (`gpt-audio-1.5`) | `openai_audio_model.py` | One model understands recordings and speaks summaries ([decision](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)). |
| FastAPI and Uvicorn | `app.py`, `route.py` | The backend's HTTP framework and server. |
| SQLModel (SQLite, in memory) | `sale_model.py`, `voice_interaction_model.py`, `voice_interaction_store.py` | Tables whose constraints guard every change, without persistence ([decision](../../../docs/architecture/adrs/drafts/temporary-proposals.md)). |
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
/api/sales
├── voice-interaction
│   └── draft
│       ├── correction
│       │   ├── cancel
│       │   └── confirm        (ledger slice, not designed here)
│       └── speak
└── form
    └── submit                 (form slice, not designed here)
```

| Endpoint | Request | Response |
| --- | --- | --- |
| `POST /voice-interaction/draft` | `multipart/form-data`: `audio` (WebM), `language` (`ar-EG`), `currency` (`EGP`) | 200 `DraftResponse` |
| `POST /voice-interaction/draft/correction` | `multipart/form-data`: `audio` (WebM), `voice_interaction_id`, `revision` (integer ≥ 1, the latest), `language` (`ar-EG`) | 200 `DraftResponse` |
| `POST /voice-interaction/draft/correction/cancel` | JSON `{"voice_interaction_id": string, "revision": int}`: the revision the correction was made against | 204, no body |
| `POST /voice-interaction/draft/speak` | JSON `{"voice_interaction_id": string, "revision": int}` | 200 `audio/mpeg`: the model's latest reply, spoken |
| `POST /voice-interaction/draft/correction/confirm` | JSON `{"voice_interaction_id": string, "revision": int}` | ledger slice |
| `POST /form/submit` | manually entered or edited details; for an agent draft, its `voice_interaction_id` and `revision` | form slice |

```
DraftResponse                       the session's latest turn
{ "voice_interaction_id": string, "revision": int,
  "language": string,               this turn's language
  "currency": string,               the session's currency
  "draft": null | {                 the draft the model understands
     "customer":   null | { "customer_id", "first_name", "middle_name",
                            "last_name", "identifying_note": string|null },
     "sale_order": null | { "products": string[], "total": int|null,
                            "paid": int|null, "remaining": int|null } },
  "reply": string }                 what the model said; it can ask a question

errors  { "error": string,       a stable code the client maps to its own words
          "detail": string,      the failure explained to the user
          "context": { string: number } }   the values the explanation uses
```

- **Requests are validated** by Pydantic models in [`schema.py`](../../src/speech_entry/schema.py); responses carry the voice interaction's meaning, following the storage model.
- **`null`** means the user did not give that detail; the client shows «غير محدد». `products` is `[]` when none were given.
- **Revision:** every turn is the session's next revision, from 1, with no special case for a reply that only asks. A correction must name the latest revision.
- **Speak** reads the model's latest reply; `revision` must be the latest.
- **Cancel:** a correction is named by its session and the revision it was made against. If it is still in flight, its turn is refused when its work ends and it is answered 499. If its turn was already kept and is still the latest, the turn is removed. Cancel answers 204 either way, so repeating it is safe.

| Status | `error` | When | `context` |
| --- | --- | --- | --- |
| 400 | `malformed_request` | A malformed request: no `audio`; `voice_interaction_id` is missing; `revision` is not an integer ≥ 1; `language` or `currency` is missing or not supported | none |
| 413 | `recording_too_large` | `audio` is larger than 25,000,000 bytes | `size_bytes`, `limit_bytes` |
| 415 | `unsupported_recording` | `audio` is not a decodable WebM recording, including an empty file | none |
| 422 | `recording_too_long` | The decoded audio is longer than 240 s | `duration_seconds`, `limit_seconds` |
| 404 | `voice_interaction_not_found` | The session is not in the store: never started, pushed out by newer sessions, or lost in a restart | none |
| 409 | `stale_revision` | `revision` is not the draft's latest revision | none |
| 502 | `audio_model_failed` | The provider is unreachable, returns an error, or replies in an unusable shape | none |
| 499 | `correction_cancelled` | The correction was cancelled while it was in flight; nothing was kept | none |

**Order:** checks run in the table's order, from 400 down to 502. Every recording problem is reported before the session is looked up. A cancel is noticed when the request saves, so 499 comes last.

**Startup:** the server reads its configuration when it starts. If the real model is selected without a `SAJELLY_AUDIO_MODEL_API_KEY`, or the model choice is unknown, it refuses to start and logs why. A misconfigured deployment is an operational failure to investigate, never an answer to a request. With `SAJELLY_AUDIO_MODEL=fake` it starts without a key.

**Messages:** the client maps each `error` to its own words; `detail` is the backend's explanation for the person.
- **Owned by the error:** each failure explains itself in a supported language, filled in with its `context`. No model is called for it.
- **Language:** the first supported language the request's `Accept-Language` names, or Egyptian Arabic.
- **Logs:** a separate technical English line, never shown to the user.
- **Spoken version:** the client gives each `error` a fixed, pre-voiced clip.

In Egyptian Arabic, the first release's language:

| `error` | `detail` |
| --- | --- |
| `malformed_request` | «حصلت مشكلة عندنا، مش منك. جرّب تاني بعد شوية.» |
| `recording_too_large` | «حجم التسجيل {size} ميجا، والحد ٢٥ ميجا. سجّل تاني وخليه أقصر.» |
| `unsupported_recording` | «مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.» |
| `recording_too_long` | «التسجيل طوله {minutes} دقايق و{seconds} ثانية، والحد ٤ دقايق. سجّل تاني وخليه أقصر.» |
| `voice_interaction_not_found` | «الملاحظة دي مبقتش موجودة. ابدأ تسجيل جديد.» |
| `stale_revision` | «في نسخة أحدث من الملاحظة دي. ابدأ تسجيل جديد.» |
| `audio_model_failed` | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |
| `correction_cancelled` | «تم إلغاء الطلب وحذف التسجيل» |

## 5. Verification

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, store revisions and eviction, size and duration limits, each failure's code and explanation | none |
| **Component** | `src/speech_entry/test/component/` | `VoiceInteractionService` through its public methods: start, correct, clarification, unusable reply, speak and its failure, stale revision | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI model against the real provider with the four [voice-entry fixtures](../../../product-backlog/data/voice_entry/audio_transcript.json), including a correction that must keep every other detail; skipped without `SAJELLY_AUDIO_MODEL_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the endpoints, every status with its code and explanation, the language of each turn and the currency a session keeps, and the health endpoint | `FakeAudioModel` |
