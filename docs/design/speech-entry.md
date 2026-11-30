# Sajelly — Low-Level Design

This document describes how Sajelly's components are built inside the boundaries of the [architecture](../architecture/README.md). The [requirements](../requirements/system_requirements.md) own the required behavior; this design shows how the components meet it.

**Diagrams:** [speech-entry classes](diagrams/speech-entry-classes.puml) · [speech-entry sequence](diagrams/speech-entry-sequence.puml)

**Implementation status:** the speech-entry backend's modules exist as documented contracts; their behavior is not yet implemented.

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
| [`pyproject.toml`](../../backend/pyproject.toml) | Declares the [dependencies](#dependencies); finds packages under `src` but leaves out the test packages; the test locations from [§6](#6-verification). |
| [`src/app.py`](../../backend/src/app.py) | Includes the speech-entry router; answers a malformed request with 400 and its human message, so that 422 keeps one meaning. |
| [`src/speech_entry/route.py`](../../backend/src/speech_entry/route.py) | The three endpoints ([§3.1](#31-http-contract)). Reads the request, calls the service, maps its errors to statuses. No rules. |
| [`src/speech_entry/schema.py`](../../backend/src/speech_entry/schema.py) | Request and response DTOs, and the `{detail}` error body. |
| [`src/speech_entry/messages.py`](../../backend/src/speech_entry/messages.py) | The human message for each failure, filled in with its context ([§3.1](#31-http-contract)). |
| [`src/speech_entry/errors.py`](../../backend/src/speech_entry/errors.py) | The service's errors, one per status ([§3.4](#34-service-and-wiring)). |
| [`src/speech_entry/media.py`](../../backend/src/speech_entry/media.py) | `validate_recording()`: size, WebM signature, decoding to WAV, duration. |
| [`src/speech_entry/proposal.py`](../../backend/src/speech_entry/proposal.py) | `Note`, `Proposal`, the balance rule and `ProposalStore`: temporary, in-memory, bounded. |
| [`src/speech_entry/audio_model.py`](../../backend/src/speech_entry/audio_model.py) | The provider contract: the `AudioModel` protocol and its DTOs. |
| [`src/speech_entry/openai_audio_model.py`](../../backend/src/speech_entry/openai_audio_model.py) | The adapter for `gpt-audio-1.5`, over HTTP with `httpx2`, without an SDK. |
| [`src/speech_entry/fake_audio_model.py`](../../backend/src/speech_entry/fake_audio_model.py) | `FakeAudioModel`: scripted replies; records what it was asked. Used by tests, and by local or CI runs without a key. |
| [`src/speech_entry/settings.py`](../../backend/src/speech_entry/settings.py) | Which audio model to use, its name and voice, and the API key, from the environment. |
| [`src/speech_entry/service.py`](../../backend/src/speech_entry/service.py) | `ProposalService`: create, correct and speak, each in order ([§4](#4-flows)). |

There is no repository module: nothing is stored durably.

### Dependencies

The [architecture](../architecture/README.md#external-dependencies) lists the system's external dependencies. This is where the speech-entry backend relies on them, and why.

| Dependency | Relied on by | Why |
| --- | --- | --- |
| OpenAI API (`gpt-audio-1.5`) | `openai_audio_model.py` | One model both understands Egyptian-Arabic recordings through function calling and speaks summaries, so there is no separate transcription or speech service ([§5](#5-decisions)). |
| FastAPI and Uvicorn | `app.py`, `route.py` | Already the backend's HTTP framework and server. |
| python-multipart | `route.py` | FastAPI needs it to read `multipart/form-data`, the format recordings arrive in. |
| PyAV (`av`) | `media.py` | The model accepts WAV or MP3, not WebM, and the 240 s limit needs the decoded length. Its wheel bundles FFmpeg's libraries, so no system `ffmpeg` and no subprocess are needed ([§5](#5-decisions)). |
| httpx2 | `openai_audio_model.py` | An async HTTP client for the provider, so no provider SDK is added. |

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
| 404 | The proposal is not in the store: never created, pushed out by newer proposals, or lost in a restart | that the note is gone |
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
| 404 | «الملاحظة دي مبقتش موجودة. ابدأ تسجيل جديد.» |
| 409 | «في نسخة أحدث من الملاحظة دي. ابدأ تسجيل جديد.» |
| 502 | «حصلت مشكلة واحنا بنفهم التسجيل، ومفيش حاجة اتغيرت في الملاحظة. جرّب تاني بعد شوية.» |

### 3.2 Audio model

[`AudioModel`](../../backend/src/speech_entry/audio_model.py) understands a customer note spoken in Egyptian Arabic and speaks text. It knows nothing about HTTP, proposals or revisions, and it cannot save anything.
- `propose` and `correct` return an `Interpretation`: the whole note with a short summary, or no note and a question.
- `speak` returns the text as MP3.
- [`OpenAIAudioModel`](../../backend/src/speech_entry/openai_audio_model.py) realizes it with `gpt-audio-1.5` and an `update_note` function call. It validates the call's arguments itself ([§5](#5-decisions)).
- [`FakeAudioModel`](../../backend/src/speech_entry/fake_audio_model.py) plays back a script and records what it was asked, for tests and for runs without a key.

### 3.3 Proposals

[`proposal.py`](../../backend/src/speech_entry/proposal.py) owns the customer note, its revisions and its balance.
- **`Note`:** one customer's purchase as the user described it.
- **`Proposal`:** one revision of a note with its summary. Its `remaining` applies [SALE-002](../requirements/sales.md#sale-002--financial-rules): the calculated balance is authoritative ([SALE-003](../requirements/sales.md#sale-003--financial-consistency)). Amounts are otherwise taken as stated; SALE-002's limits and SALE-003's inconsistency report are not realized by this component.
- **`ProposalStore`:** a bounded queue of 100 proposals in memory. A stale base revision raises `StaleRevision`, and a missing proposal raises `ProposalNotFound`.

### 3.4 Service and wiring

- **[`ProposalService`](../../backend/src/speech_entry/service.py):** creates, corrects and speaks proposals, in the order of [§4](#4-flows).
- **[`errors.py`](../../backend/src/speech_entry/errors.py):** names each failure, and [`route.py`](../../backend/src/speech_entry/route.py) answers each with its status from [§3.1](#31-http-contract).
- **The route** chooses the audio model from [`AudioModelSettings`](../../backend/src/speech_entry/settings.py), passes it to the service, and serves the three endpoints.
- **Model choice:** `SAJELLY_AUDIO_MODEL` selects the real model (`openai`, the default, which needs `OPENAI_API_KEY`) or the scripted `fake`.
- **Tests:** system tests override the route's dependencies with a `FakeAudioModel`; component tests construct the service directly.

## 4. Flows

See the [sequence diagram](diagrams/speech-entry-sequence.puml).

**Create and correct:**
1. **Validate** the request and the recording. For a correction, look up the proposal (404) and its revision (409). Each failure returns its status in the [§3.1](#31-http-contract) order, and nothing reaches the model before this step passes.
2. **Ask the model:** `propose(audio)`, or `correct(audio, current)` with the proposal's current note.
3. **Store the result:**
   - **A note:** calculate remaining. If the note differs from the current one, store it as the next revision (`create` gives revision 1, `replace` the next one); if it is the same, the revision stays.
   - **A clarification:** the revision stays, and the question becomes its summary (`set_summary`). A new proposal gets an empty revision 1, every detail «غير محدد», so the user has something to correct.
4. **Respond** 200 with the note and summary.

**Speak:** look up the proposal (404) and check the revision (409), then call `speak(summary)`, and return the audio or 502. Nothing changes.

**Failures:**
- **Model failure or unusable reply** in step 2: nothing is stored and the backend returns 502. The note on screen stays as it was.
- **Stale base:** if the base became stale during the request, the store in step 3 raises `StaleRevision` and the backend returns 409. Nothing is stored.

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

### Corrections replace the whole note

Each interpretation of a correction is a complete note and becomes the next revision; there is no merging. Keeping unrelated details unchanged ([DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft)) is therefore the model's job, and the user checks it on review. The real-provider tests are its evidence ([§6](#6-verification)).

### Malformed function call

Invalid JSON, wrong types, an unknown function or an empty summary is a provider failure. The backend returns 502 with its human message, stores nothing and does not retry. Failure recovery ([VOICE-006](../requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures)) is not realized by this component.

### Cancellation

The API has no cancel operation; a request is answered as usual. On Cancel the client discards the whole note and returns to Ready. A result the backend finishes after a cancel therefore reaches no one: no client holds that proposal any more, and the bounded store pushes it out with the oldest entries. Nothing is saved either way.

### Lifetime of temporary state

Confirm, Cancel and abandoning send nothing, so the store bounds itself: it holds at most 100 proposals, and when a 101st arrives, the one changed longest ago leaves. A proposal pushed out answers 404, as does every proposal after a backend restart.

The backend keeps no recordings. Starlette may spool a large upload to a temporary file for the duration of the request and deletes it afterwards. The decoded audio lives only in memory for the request.

### Duration on the server

The backend decodes the WebM audio with PyAV (`av` on PyPI). Duration is the number of decoded samples divided by the decoder's sample rate, measured before resampling to the model's 24 kHz WAV.

- More than 240 s is rejected; exactly 240 s is accepted ([VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information)).
- The backend judges only what it receives and allows no tolerance. Keeping a recording within the limit is the client's concern.

**Rejected alternative:** running a system `ffmpeg` in a subprocess. It needs `ffmpeg` on every host and in CI, and Bandit exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.

## 6. Verification

| Level | Location | Verifies | Model |
| --- | --- | --- | --- |
| **Unit** | `src/speech_entry/test/unit/` | One rule each: balance, store revisions and eviction, size and duration limits, messages with their context | none |
| **Component** | `src/speech_entry/test/component/` | `ProposalService` through its public methods: create, correct, unchanged note, clarification, unusable reply, speak and its failure, stale base, cancellation | `FakeAudioModel` |
| **Integration** | `test/integration/` | The OpenAI adapter against the real provider with the four [voice-entry fixtures](../../product-backlog/data/voice_entry/audio_transcript.json); skipped without `OPENAI_API_KEY` | real |
| **System** | `test/system/` | The assembled app over HTTP: the three endpoints, every status in [§3.1](#31-http-contract) with its message, the request rules and the 200 bodies, plus the health endpoint | `FakeAudioModel` |

- **Exact limits** are unit-tested on the checks themselves: 25,000,000 bytes passes and 25,000,001 fails; 240 s of decoded samples passes and one sample more fails.
- **Over-limit recordings** at system level are generated with PyAV inside the test: a WebM of about 250 s for 422, and 25,000,001 bytes for 413. No large fixture is committed.
- **DRAFT-003 evidence:** a real-provider correction that changes only the payment checks that the model keeps every other detail.
- **Configuration:** pytest discovers `src` and `test` with `--import-mode=importlib`; coverage and Bandit skip `src/**/test`; packaging leaves out the test packages.
