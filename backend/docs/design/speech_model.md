# 🧠 Speech Model — Low-Level Design

[Architecture](../../../docs/architecture/speech_model.md) · [Requirements](../../../docs/requirements/speech_model.md)

## 🧩 Interface

```mermaid
classDiagram
    class SpeechModel {
        <<Protocol>>
        +interpret(user_input: SpeechInput, context: ConversationContext) TurnAnswer
        +speak(text: str, language: str) SpokenAudio
    }
    class OpenAISpeechModel
    class StubSpeechModel
    SpeechModel <|.. OpenAISpeechModel
    SpeechModel <|.. StubSpeechModel
```

Both operations are asynchronous. The adapter supplies the trusted system instruction separately from the caller's user input and conversation context.

## 📦 Data contracts

```mermaid
classDiagram
    direction TB
    class SpeechInput
    class AudioInput {
        +bytes wav
    }
    class Locale {
        +str language
        +str currency
    }
    class ConversationContext {
        +Optional~str~ previous_reply
    }
    class TurnAnswer {
        +str reply
    }
    class SpokenAudio {
        +bytes mp3
    }
    class SaleNoteDraft
    class CustomerDraft {
        +Optional~str~ first_name
        +Optional~str~ middle_name
        +Optional~str~ last_name
        +Optional~str~ identifying_note
    }
    class SaleOrderDraft {
        +list~str~ products
        +Optional~Decimal~ total
        +Optional~Decimal~ paid
        +Optional~Decimal~ stated_remaining
    }
    SpeechInput "1" *-- "1" AudioInput : audio
    SpeechInput "1" *-- "1" Locale : locale
    ConversationContext --> "0..1" SaleNoteDraft : current_note
    TurnAnswer "1" *-- "0..1" SaleNoteDraft : draft
    SaleNoteDraft "1" *-- "0..1" CustomerDraft : customer
    SaleNoteDraft "1" *-- "0..1" SaleOrderDraft : sale_order
```

The current note and previous reply are independently optional. Initially the context is empty; a clarification may leave only the previous reply. The context references the caller's note, whereas the answer owns its proposed note. A reply is non-blank.

Use non-table Pydantic models for the draft and answer; derive the provider schema from them. Unknown fields default to `None` and products to an empty list. Currency comes from the locale (initially `ar-EG` / `EGP`); neither customer IDs nor calculated balances belong to model output. Audio formats and playability follow the linked architecture and requirements.

Use finite `Decimal` amounts, including zero, negative and fractional values. Accept decimal JSON numbers or strings without float conversion; reject booleans, non-numeric and non-finite values. Serialize decimals as strings for lossless round trips.

## 🔌 OpenAI adapter

Use one non-streaming Chat Completions request per operation.

```mermaid
sequenceDiagram
    participant C as Caller
    participant M as OpenAISpeechModel
    participant O as OpenAI
    C->>M: interpret(user_input, context)
    M->>O: System instruction + WAV + locale + context + return_answer schema
    O-->>M: Tool arguments
    M->>M: Parse and validate TurnAnswer
    M-->>C: TurnAnswer or SpeechModelError
```

- **Interpret:** send the system instruction separately from base64 WAV, locale and conversation context. Request text modality and one `return_answer` function call, with arguments generated from `TurnAnswer` (reply plus optional draft). This is a result envelope, not an executable business action. Require exactly one expected call; reject malformed, refused, truncated or unusable responses. No second completion is needed to retrieve the reply.
- **Speak:** send supplied text and language, request audio output as MP3 with the configured voice, and decode the returned base64 audio. No tools or note context. Require nonempty MP3 with decodable audio frames; a header alone is not playable. The prompt requests verbatim speech; real-provider evaluation establishes fidelity.
- Use `httpx2` as the async HTTP client; promote the existing test dependency to runtime in realization. Use a finite configurable request timeout (proposed default 60 seconds); no automatic retries in this slice. Preserve caller cancellation. Do not expose credentials, recordings or raw provider payloads in errors.

[Model documentation](https://developers.openai.com/api/docs/models/gpt-audio-1.5) · [Audio guide](https://developers.openai.com/api/docs/guides/audio-chat-completions) · [API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## 🧪 Scripted stub

Reuse the sequential script and request recording from #127. Record the full interpretation request (including context) and speak request (text and language). Return the next scripted answer or raise its scripted failure. Preserve the interruption callback. Missing script entries are test setup errors, not provider failures. Require explicitly configured playable MP3 for successful speech; remove the old header-only default.

## ⚙️ Configuration and failures

| Configuration | Contract |
| --- | --- |
| `kind` | `openai` or `stub`, default `openai`. |
| `api_key` | Required for OpenAI only. |
| `model` | Initially `gpt-audio-1.5`. |
| `voice` | Initially `coral`; no unsupported model/voice combinations. |
| `timeout_seconds` | Finite positive provider timeout. |

Composition selects the implementation once. Proposed environment names: `SAJELLY_SPEECH_MODEL`, `OPENAI_API_KEY`, `SAJELLY_OPENAI_MODEL`, `SAJELLY_OPENAI_VOICE`, `SAJELLY_OPENAI_TIMEOUT_SECONDS`. Validate configuration at startup; only the real provider requires a key. The initial supported model and voice are the existing defaults; expand the allowlist only with evidence.

| Outcome | Contract |
| --- | --- |
| Successful clarification | `TurnAnswer` with reply and no draft. |
| Invalid input | `SpeechModelInputError` (`speech_model_invalid_input`); no provider call for blank speech text or unsupported locale/language. Decoded WAV is the caller's precondition. |
| Unusable provider result / timeout / transport failure | `SpeechModelError` (`speech_model_failed`), no successful result. |
| Invalid startup configuration | `SpeechModelNotConfigured`; application refuses to start. |

Request errors follow the existing `SajellyError` contract; use separate localized messages for interpretation and speech failure, without claiming that business data was saved or changed.

## 📁 Physical structure

Planned paths under `backend/src/speech_entry/`:

| Module | Responsibility |
| --- | --- |
| `speech_model.py` | Protocol, user input, audio values, locale, context, answer, model format and request errors. |
| `sale_model.py` | Non-table customer, sale and note values. |
| `openai_speech_model.py` | Provider request mapping, validation and response mapping. |
| `stub_speech_model.py` | Scripted responses and request observation. |
| `settings.py` | Speech Model settings and configuration validation. |

The service's working recording acceptance remains unchanged; RED updates affected imports and callers to the new names. Do not restore #127's media decoder or persistence tables. Storage and transport contracts are separate work.
