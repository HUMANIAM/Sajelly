# Sajelly Backend — Low-Level Design

This document describes the intended design. The revised audio decoder interface and duration failure contract are introduced in the corresponding RED contribution; until then the existing code contracts remain unchanged.

**Decisions:**
- [One audio model understands and speaks](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)
- [The backend checks every recording before the model hears it](../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)
- [Temporary proposals in a bounded store](../../../docs/architecture/adrs/drafts/temporary-proposals.md)

## 1. Component

The `speech_entry` package realizes the [Interaction Layer](../../../docs/architecture/interaction-layer.md)'s **Speech Workflow**, **Provider Adapters**, **Active proposal** and the balance part of **Customer and Sale Rules**. It runs a voice interaction session that drafts a sale, through three operations:
- **start** the session with a recording
- **correct** the draft with another recording
- **speak** a report on request

The session is a list of turns: each keeps the user's recording, its language and currency, and the audio model's answer, and every turn is the session's next revision. Each turn has a state: a correction is ongoing while the model works, then becomes the draft, and the draft it replaces becomes corrected; a cancelled correction stays cancelled, and a correction the model cannot answer becomes failed. Neither replaces the draft. A session always has exactly one draft; on confirmation it is copied to the ledger (its own slice).

Requirements realized:
- [VOICE-001](../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer): one customer
- [VOICE-003](../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing) and [DRAFT-003](../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft): spoken correction
- the recording rules of [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- the backend side of [VOICE-007](../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) and [DRAFT-002](../../../docs/requirements/drafts.md#draft-002--review-proposed-details): the note, its summary, and failures with a code the client maps and an explanation in the user's language

The component does not:
- store anything durably, authenticate, or save on Confirm
- recover from failures
- validate amounts or report inconsistencies

Confirm, in this slice, sends no request. Cancel names the session; its ongoing correction is cancelled and the draft stays as it was ([decision](../../../docs/architecture/adrs/drafts/temporary-proposals.md)).

**Language and currency:** each recording names the language it is spoken in and the currency of its amounts, so the user can switch either mid-conversation. The first release supports Egyptian Arabic (`ar-EG`) and Egyptian pounds (`EGP`), listed in [`schema.py`](../../src/speech_entry/schema.py); the rest of the component takes them as values.

**Example:** طارق حسين bought an عجانة حلة صغيرة for 15,000 EGP and paid 3,000 EGP.
1. The recording goes to `POST /voice-interaction/draft` with `language` `ar-EG` and `currency` `EGP`. The model returns the whole note and a summary, and the backend calculates remaining 12,000 and stores revision 1.
2. The user taps Play; the client sends the reply to `POST /speak`.
3. The user says «هو دفع ٤ آلاف مش ٣». The recording goes to `POST /voice-interaction/draft/correction` with the session's id, `language` `ar-EG` and `currency` `EGP`. The model returns the whole corrected note, and the backend recalculates remaining 11,000 and returns revision 2.

## 2. Physical structure

Each module documents its own contracts in code.

| Path (`Sajelly/backend/`) | Responsibility |
| --- | --- |
| [`pyproject.toml`](../../pyproject.toml) | Declares the [dependencies](#dependencies) and finds the packages under `src`. |
| [`src/app.py`](../../src/app.py) | Assembles the application and includes the speech-entry routers. Each time it starts, it reads its configuration and builds what every request shares: the audio model the configuration selects and one empty voice interaction store. |
| [`src/config.py`](../../src/config.py) | Sajelly's configuration, read once from the environment; it builds the audio model settings. |
| [`src/speech_entry/route.py`](../../src/speech_entry/route.py) | The endpoints of the [HTTP contract](#4-http-contract), the wiring of configuration, model and service, and the status for each failure. No rules. |
| [`src/speech_entry/schema.py`](../../src/speech_entry/schema.py) | What the endpoints receive and send, the supported languages and currencies, and `SajellyRequestValidationError` for a request that does not match its model. |
| [`src/speech_entry/errors.py`](../../src/speech_entry/errors.py) | `SajellyError`, the shape every failure shares: a stable code, the values that explain it, and a message per language. Each layer defines its failures beside the rule that raises them. |
| [`src/speech_entry/audio_decoder.py`](../../src/speech_entry/audio_decoder.py) | Decodes a recording to the requested `DecodeTarget` within a supplied duration limit and identifies the source container. Owns the physical output bound and its enforcement. PyAV stays behind the contract; the audio decoder decides nothing about Sajelly's recording policy. |
| [`src/speech_entry/sale_model.py`](../../src/speech_entry/sale_model.py) | The customer and sale drafts, with the balance rule, and the confirmed ledger records. |
| [`src/speech_entry/voice_interaction_model.py`](../../src/speech_entry/voice_interaction_model.py) | The voice interaction session and its turns, the `Locale` each turn is spoken in, the `VoiceRecording` a turn keeps (a submitted recording with its locale), the audio model's answer (`TurnAnswer`) and the draft it carries (`SaleNoteDraft`), with the constraints the database enforces. |
| [`src/speech_entry/voice_interaction_store.py`](../../src/speech_entry/voice_interaction_store.py) | The store's interface, `VoiceInteractionStore`: only what the service needs (open, begin, complete, fail or cancel a correction, get the draft), its errors, and its bound, `MAX_VOICE_INTERACTIONS`. |
| [`src/speech_entry/sqlite_voice_interaction_store.py`](../../src/speech_entry/sqlite_voice_interaction_store.py) | The store backed by an in-memory SQLite database through SQLModel. |
| [`src/speech_entry/audio_model.py`](../../src/speech_entry/audio_model.py) | Defines the audio-model interface, the audio it hears (`AudioInput`, WAV in `MODEL_AUDIO_FORMAT`) and speaks (`SpokenAudio`, MP3), the provider-neutral settings an audio model is constructed with, and its error. It answers in the `TurnAnswer` a turn keeps. |
| [`src/speech_entry/openai_audio_model.py`](../../src/speech_entry/openai_audio_model.py) | The audio model backed by OpenAI. |
| [`src/speech_entry/stub_audio_model.py`](../../src/speech_entry/stub_audio_model.py) | A scripted audio model, for running the backend without a provider. It starts with no answers; whoever runs it, such as a test, scripts them and reads what it was asked. |
| [`src/speech_entry/service.py`](../../src/speech_entry/service.py) | Coordinates each request: checks the business rules, delegates to the audio model and the voice interaction store, and returns the outcome. Both collaborators are injected, so tests can replace them. Holds Sajelly's recording rules (`validate_recording`): the encoded size limit first, then bounded decoding through `audio_decoder.py` and the accepted containers, with the error for each refused recording. |

### Dependencies

The [architecture](../../../docs/architecture/README.md#external-dependencies) lists the system's external dependencies. This is where the component relies on them, and why.

| Dependency | Relied on by | Why |
| --- | --- | --- |
| OpenAI API (`gpt-audio-1.5`) | `openai_audio_model.py` | One model understands recordings and speaks summaries ([decision](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)). |
| FastAPI and Uvicorn | `app.py`, `route.py` | The backend's HTTP framework and server. Code that uses FastAPI follows the agent skill bundled with the installed version, at `fastapi/.agents/skills/fastapi/SKILL.md` in the environment's `site-packages`, for example `.venv/lib/python3.11/site-packages/fastapi/.agents/skills/fastapi/SKILL.md`. |
| SQLModel (SQLite, in memory) | `sale_model.py`, `voice_interaction_model.py`, `sqlite_voice_interaction_store.py` | Tables whose constraints guard every change, without persistence ([decision](../../../docs/architecture/adrs/drafts/temporary-proposals.md)). |
| pydantic-settings | `config.py` | Reads and checks the configuration from the environment once, when the server starts. |
| python-multipart | `route.py` | FastAPI needs it to read `multipart/form-data`, the format recordings arrive in. |
| PyAV (`av`) | `audio_decoder.py` | Decodes recordings to WAV ([decision](../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)). |
| httpx2 | `openai_audio_model.py` | An async HTTP client for the provider, so no provider SDK is added. |

### Bounded recording decoding

The service owns the limits in [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information): `MAX_RECORDING_BYTES = 2_000_000` and `MAX_RECORDING_SECONDS = 180`. It rejects empty and oversized encoded recordings before decoding.

The service supplies the duration constraint and the model's requested output format (`MODEL_AUDIO_FORMAT`, owned by `audio_model.py`). The service does not calculate the physical size of decoded audio.

The intended public audio decoder contract is:

```python
class DecodeFormat(Enum):
    WAV_PCM16 = "wav_pcm16"

@dataclass(frozen=True)
class DecodeTarget:
    format: DecodeFormat
    channels: int
    sample_rate: int

def decode_to(
    recording: bytes,
    target: DecodeTarget,
    max_seconds: float,
) -> DecodedRecording: ...
```

`DecodedRecording` contains the source `container: Container` and the decoded `audio: bytes` in the requested target. `DecodeFormat` lists supported output formats; only WAV with 16-bit PCM is supported in this slice. No additional decoder or dispatch abstraction is required. `AudioInput` remains WAV-specific to the audio model.

The caller supplies a finite, nonnegative maximum duration in seconds. The audio decoder derives the output bound from the duration and target format, permitting complete normalized sample frames up to and including that bound. For the current 24,000 Hz mono PCM16 target, 180 seconds permits 8,640,000 PCM bytes. The audio decoder counts normalized output incrementally, including output from flushing, and checks each chunk before accumulating it. It raises `DecodedDurationExceeded` if the next chunk would exceed the duration bound; no partial recording is returned. The bound excludes container headers and decoder/resampler overhead and does not guarantee total process memory. `UndecodableRecording` retains its existing meaning.

The service calls `decode_to(recording, MODEL_AUDIO_FORMAT, MAX_RECORDING_SECONDS)`. It maps `DecodedDurationExceeded` to `RecordingTooLong` with `limit_minutes=MAX_RECORDING_SECONDS / 60`, and `UndecodableRecording` to `UnsupportedRecording`. On successful decoding it checks the returned container against `SUPPORTED_CONTAINERS` before wrapping the decoded audio as `AudioInput`. The first detected failure is reported; a duration violation during decoding is reported even if the container would later be rejected. Neither the model nor the interaction store is called for a rejected recording. Initial and correction recordings follow the same validation.

The duration error keeps its existing code and HTTP status. Its context carries the policy limit in minutes for the user-facing explanation, and the existing localization mechanism formats that value in the user's language. The service supplies the value from its duration policy; the audio decoder interface still takes seconds. No model is called for this failure.

## 3. Logical structure

| View | Shows | Review question |
| --- | --- | --- |
| [Classes](diagrams/speech-entry-classes.puml) | The modules' classes and how they collaborate | Does each class own one responsibility, and does the audio model know nothing about its consumers? |
| [Sequence](diagrams/speech-entry-sequence.puml) | Create, correct and speak, with where each failure arises | Is every recording problem reported before the model is called, and does the draft change only after the model answers? |

The Contributor renders the images.

## 4. HTTP contract

```
/api/sales
├── voice-interaction
│   └── draft
│       └── correction
│           ├── cancel
│           └── confirm        (ledger slice, not designed here)
├── speak
└── form
    └── submit                 (form slice, not designed here)
```

| Endpoint | Request | Response |
| --- | --- | --- |
| `POST /voice-interaction/draft` | `multipart/form-data`: `audio` (WebM or Matroska), `language` (`ar-EG`), `currency` (`EGP`) | 200 `SaleDraftResponse` |
| `POST /voice-interaction/draft/correction` | `multipart/form-data`: `audio` (WebM or Matroska), `voice_interaction_id`, `language` (`ar-EG`), `currency` (`EGP`) | 200 `SaleDraftCorrectionResponse` (the shape of `SaleDraftResponse`) |
| `POST /voice-interaction/draft/correction/cancel` | JSON `{"voice_interaction_id": string}` | 204, no body |
| `POST /speak` | JSON `{"report": string}` | 200 `audio/mpeg`: the report, spoken |
| `POST /voice-interaction/draft/correction/confirm` | JSON `{"voice_interaction_id": string, "revision": int}` | ledger slice |
| `POST /form/submit` | manually entered or edited details; for an agent draft, its `voice_interaction_id` and `revision` | form slice |

```
SaleDraftResponse                   the session's latest turn
{ "voice_interaction_id": string, "revision": int,
  "language": string,               this turn's language
  "currency": string,               this turn's currency
  "draft": null | {                 the draft the model understands
     "customer":   null | { "customer_id", "first_name", "middle_name",
                            "last_name", "identifying_note": string|null },
     "sale_order": null | { "products": string[], "total": int|null,
                            "paid": int|null, "remaining": int|null } },
  "reply": string }                 what the model said; it can ask a question

errors  { "error": string,       a stable code the client maps to its own words
          "detail": string,      the failure explained to the user
          "context": { string: number | string } }   the values the explanation uses
```

- **Requests are validated** by Pydantic models in [`schema.py`](../../src/speech_entry/schema.py), which all inherit `SajellyRequest`, so a rejected request raises `SajellyRequestValidationError`; responses carry the voice interaction's meaning, following the storage model.
- **No sale understood:** `draft` is `null`, and the model's `reply` says what it could not understand and which details a sale requires. The turn is still the session's draft, so the user corrects it.
- **`null`** means the user did not give that detail; the client shows «غير محدد». `products` is `[]` when none were given.
- **Revision:** every turn is the session's next revision, from 1, with no special case for a reply that only asks. A correction always applies to the draft, so it names no revision; at most one correction is ongoing.
- **Speak** speaks any report the client sends; it needs no session. The language it speaks in is fixed for now, in `openai_audio_model.py`.
- **Cancel:** names only the session. If a correction is ongoing, its turn becomes cancelled: when the model answers, the answer is kept on that turn, the request is answered 499, and the draft stays as it was. Without an ongoing correction, the cancel is answered 409 `no_ongoing_correction`; the first draft can never be cancelled.

| Status | `error` | When | `context` |
| --- | --- | --- | --- |
| 400 | `malformed_request` | The request does not match its model in `schema.py`: for example, no `audio`, no `voice_interaction_id`, or a `language` or `currency` that is missing or not supported. A rule beyond the model is its owner's failure, below | `field`, `expected`: the first field that failed |
| 413 | `recording_too_large` | `audio` is larger than `MAX_RECORDING_BYTES` | `size_mb`, `limit_mb` |
| 415 | `unsupported_recording` | `audio` is not decodable WebM or Matroska audio, including one with no samples | none |
| 422 | `empty_recording` | `audio` is empty | none |
| 422 | `recording_too_long` | Recording duration exceeds `MAX_RECORDING_SECONDS` | `limit_minutes` |
| 404 | `voice_interaction_not_found` | The session is not in the store: never started, pushed out by newer sessions, or lost in a restart | none |
| 409 | `ongoing_correction` | A correction arrives while the session has one ongoing | none |
| 409 | `no_ongoing_correction` | A cancel arrives while the session has no ongoing correction | none |
| 502 | `audio_model_failed` | The provider is unreachable, returns an error, or replies in an unusable shape. A correction is kept as failed, the draft stays as it was, and the session takes the next correction | none |
| 499 | `correction_cancelled` | The correction was cancelled while it was ongoing; its answer is kept, and the draft stays as it was | none |

**Order:** validate the request schema first, then check empty and oversized encoded recordings, then perform bounded decoding and check the returned container. Report the first failure according to the recording validation contract above. Every recording problem is reported before the session is looked up. A cancel is noticed when the model's answer is kept, so 499 comes last.

**Startup:** the server reads its configuration when it starts. If the real model is selected without a `SAJELLY_AUDIO_MODEL_API_KEY`, or the model choice is unknown, it refuses to start and logs why. A misconfigured deployment is an operational failure to investigate, never an answer to a request. With `SAJELLY_AUDIO_MODEL=stub` it starts without a key, with an audio model that answers only what is scripted. Each start begins with an empty store.

**Messages:** the client maps each `error` to its own words; `detail` is the backend's explanation for the person.
- **Owned by the error:** each failure is a `SajellyError` and explains itself in a supported language, filled in with its `context`. No model is called for it. The route only gives each one its status.
- **Language:** the first supported language the request's `Accept-Language` names, or Egyptian Arabic.
- **Logs:** a separate technical English line, never shown to the user.
- **Spoken version:** the client gives each `error` a fixed, pre-voiced clip.

In Egyptian Arabic, the first release's language:

| `error` | `detail` |
| --- | --- |
| `malformed_request` | «الطلب فيه مشكلة في {field}: المتوقع {expected}. صحّح الطلب وابعته تاني.» |
| `recording_too_large` | «حجم التسجيل {size_mb} ميجا، والحد {limit_mb} ميجا. سجّل تاني وخليه أقصر.» |
| `unsupported_recording` | «مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.» |
| `empty_recording` | «التسجيل فاضي. سجّل تاني من التطبيق.» |
| `recording_too_long` | «التسجيل أطول من {limit_minutes} دقايق. سجّل تاني وخليه أقصر.» |
| `voice_interaction_not_found` | «الملاحظة دي مبقتش موجودة. ابدأ تسجيل جديد.» |
| `ongoing_correction` | «لسه بنفهم التصحيح اللي فات. استنى شوية أو ألغيه.» |
| `no_ongoing_correction` | «مفيش تصحيح شغال دلوقتي، والملاحظة زي ما هي.» |
| `audio_model_failed` | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |
| `correction_cancelled` | «تم إلغاء الطلب» |

## 5. Verification

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `test/speech_entry/unit/` | One rule each: balance, the turn lifecycle and eviction, the size limit, each failure's code and explanation. `VoiceInteractionService` with both collaborators injected: the order of its calls, each failure it passes on, a failed and a cancelled correction, and speak | none, or test doubles of both collaborators |
| **Component** | `test/speech_entry/component/` | `VoiceInteractionService` with the real `SqliteVoiceInteractionStore`: start, correct, clarification, unusable reply, an ongoing correction and its cancel, speak and its failure | `StubAudioModel` |
| **Integration** | `test/integration/` | The OpenAI model against the real provider with the four [voice-entry fixtures](../../../product-backlog/data/voice_entry/audio_transcript.json), including a correction that must keep every other detail; skipped without `SAJELLY_AUDIO_MODEL_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the endpoints, every status with its code and explanation, the language and currency of each turn, and the health endpoint | `StubAudioModel`, as the app runs with `SAJELLY_AUDIO_MODEL=stub` |
