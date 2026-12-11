# 🧠 Speech Model — Low-Level Design

[Architecture](../../../docs/architecture/speech_model.md) · [Requirements](../../../docs/requirements/speech_model.md)

## 🧩 Interface

```mermaid
classDiagram
    class SpeechModel {
        <<Protocol>>
        +understand(audio, locale, context) TurnAnswer
        +speak(text, language) SpokenAudio
    }
    class OpenAISpeechModel
    class StubSpeechModel
    SpeechModel <|.. OpenAISpeechModel
    SpeechModel <|.. StubSpeechModel
```

```python
class SpeechModel(Protocol):
    async def understand(
        self, audio: AudioInput, locale: Locale,
        context: ConversationContext,
    ) -> TurnAnswer: ...

    async def speak(self, text: str, language: str) -> SpokenAudio: ...
```

One understanding operation handles both initial recordings and corrections. The caller supplies context; the model keeps no conversation state.

## 📦 Data contracts

| Value | Fields |
| --- | --- |
| `AudioInput` | `wav: bytes` in the architecture's input format. |
| `Locale` | `language: str`, `currency: str`; initially `ar-EG`, `EGP`. |
| `ConversationContext` | `current_note: SaleNoteDraft \| None = None`, `previous_reply: str \| None = None`. |
| `TurnAnswer` | `reply: str` (non-blank), `draft: SaleNoteDraft \| None = None`. |
| `SpokenAudio` | `mp3: bytes` containing playable MP3. |

```mermaid
classDiagram
    class SaleNoteDraft
    class CustomerDraft {
        first_name: str?
        middle_name: str?
        last_name: str?
        identifying_note: str?
    }
    class SaleOrderDraft {
        products: list[str]
        total: Decimal?
        paid: Decimal?
        stated_remaining: Decimal?
    }
    SaleNoteDraft *-- "0..1" CustomerDraft : customer
    SaleNoteDraft *-- "0..1" SaleOrderDraft : sale_order
```

Use non-table Pydantic models for the draft and answer; generate the provider schema from those models. Each unknown field is absent or null; products default to an empty list. Currency comes from the supplied locale, not a guessed provider value. A draft can be incomplete. It has no provider-assigned customer ID or calculated balance.

Use finite `Decimal` amounts, including zero, negative and fractional values. Accept decimal JSON numbers or decimal strings without float conversion; reject booleans, non-numeric values and non-finite numbers. Serialize decimal values as strings for lossless round trips. Do not validate financial limits or calculate a balance here.

A changed draft is a whole note, not a patch. When no change is understood, return no draft. A reply can ask a question even when a draft exists.

## 🔌 OpenAI adapter

Use one non-streaming Chat Completions request per operation.

```mermaid
sequenceDiagram
    participant C as Caller
    participant M as OpenAISpeechModel
    participant O as OpenAI
    C->>M: understand(audio, locale, context)
    M->>O: WAV + context + return_answer schema
    O-->>M: Tool arguments
    M->>M: Parse and validate TurnAnswer
    M-->>C: TurnAnswer or SpeechModelError
```

- **Understand:** send base64 WAV, locale, current note and previous reply independently. Request text modality and one `return_answer` function call, with arguments generated from `TurnAnswer` (reply plus optional draft). This is a result envelope, not an executable business action. Require exactly one expected call; reject malformed, refused, truncated or unusable responses. No second completion is needed to retrieve the reply.
- **Speak:** send supplied text and language, request audio output as MP3 with the configured voice, and decode the returned base64 audio. No tools or note context. Require nonempty MP3 with decodable audio frames; a header alone is not playable. The prompt requests verbatim speech; real-provider evaluation establishes fidelity.
- Use `httpx2` as the async HTTP client; promote the existing test dependency to runtime in realization. Use a finite configurable request timeout (proposed default 60 seconds); no automatic retries in this slice. Preserve caller cancellation. Do not expose credentials, recordings or raw provider payloads in errors.

[Model documentation](https://developers.openai.com/api/docs/models/gpt-audio-1.5) · [Audio guide](https://developers.openai.com/api/docs/guides/audio-chat-completions) · [API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## 🧪 Scripted stub

Reuse the sequential script and request recording from #127. Record the full understanding request (including context) and speak request (text and language). Return the next scripted answer or raise its scripted failure. Preserve the interruption callback. Missing script entries are test setup errors, not provider failures. Require explicitly configured playable MP3 for successful speech; remove the old header-only default.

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

Request errors follow the existing `SajellyError` contract; use separate localized messages for understanding and speech failure, without claiming that business data was saved or changed.

## 📁 Physical structure

Planned paths under `backend/src/speech_entry/`:

| Module | Responsibility |
| --- | --- |
| `speech_model.py` | Protocol, audio values, locale, context, answer, model format and request errors. |
| `sale_model.py` | Non-table customer, sale and note values. |
| `openai_speech_model.py` | Provider request mapping, validation and response mapping. |
| `stub_speech_model.py` | Scripted responses and request observation. |
| `settings.py` | Speech Model settings and configuration validation. |

The service's working recording acceptance remains unchanged; RED updates affected imports and callers to the new names. Do not restore #127's media decoder or persistence tables. Storage and transport contracts are separate work.
