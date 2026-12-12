# 🧠 Speech Model: Low-Level Design

[Architecture](../../../docs/architecture/speech_model.md) · [Requirements](../../../docs/requirements/speech_model.md)

## 🧩 Class diagrams

### Speech Model and its contracts

```mermaid
classDiagram
    direction TB

    class SpeechModel {
        <<Protocol>>
        +interpret(user_input: SpeechInput, context: ConversationContext) TurnAnswer
        +speak(text: str, language: str) SpokenAudio
    }

    class OpenAISpeechModel
    class StubSpeechModel

    class SpeechInput {
        +audio: AudioInput
        +locale: Locale
    }

    class ConversationContext {
        +last_draft: Optional~SaleNoteDraft~
        +last_reply: Optional~str~
    }

    class TurnAnswer {
        +draft: Optional~SaleNoteDraft~
        +reply: str
    }

    class SpokenAudio {
        +mp3: bytes
    }

    SpeechModel <|.. OpenAISpeechModel
    SpeechModel <|.. StubSpeechModel
    SpeechModel ..> SpeechInput
    SpeechModel ..> ConversationContext
    SpeechModel ..> TurnAnswer
    SpeechModel ..> SpokenAudio

    ConversationContext --> "0..1" SaleNoteDraft : last_draft
    TurnAnswer "1" *-- "0..1" SaleNoteDraft : draft
```

Both operations are asynchronous.

### Data model relationships

```mermaid
classDiagram
    direction TB

    class SpeechInput {
        +audio: AudioInput
        +locale: Locale
    }

    class AudioInput {
        +wav: bytes
    }

    class Locale {
        +language: str
        +currency: str
    }

    class ConversationContext {
        +last_draft: Optional~SaleNoteDraft~
        +last_reply: Optional~str~
    }

    class TurnAnswer {
        +draft: Optional~SaleNoteDraft~
        +reply: str
    }

    class SaleNoteDraft {
        +customer: Optional~CustomerDraft~
        +sale_order: Optional~SaleOrderDraft~
    }

    class CustomerDraft {
        +first_name: Optional~str~
        +middle_name: Optional~str~
        +last_name: Optional~str~
        +identifying_note: Optional~str~
    }

    class SaleOrderDraft {
        +products: list~str~
        +total: Optional~Decimal~
        +paid: Optional~Decimal~
        +stated_remaining: Optional~Decimal~
    }

    SpeechInput "1" *-- "1" AudioInput
    SpeechInput "1" *-- "1" Locale
    ConversationContext --> "0..1" SaleNoteDraft : last_draft
    TurnAnswer "1" *-- "0..1" SaleNoteDraft : draft
    SaleNoteDraft "1" *-- "0..1" CustomerDraft
    SaleNoteDraft "1" *-- "0..1" SaleOrderDraft
```

The reply can summarize the user's information or ask a question.

### JSON contract

The [JSON Schema](../../../product-backlog/data/voice_entry/speech_model.schema.json) expresses the data contracts in a machine-readable form. Acceptance fixtures reuse its draft and locale definitions; provider replies must satisfy `TurnAnswer`.

Validate JSON before mapping it to the typed contract. Reject missing or extra fields, incorrect types and malformed JSON as `SpeechModelError`. Represent absent optional values as `null`. Preserve numeric values as `Decimal`, including fractional or inconsistent amounts; financial validation belongs to Sajelly.

During realization, derive the runtime schema from the typed models (for example Pydantic) and verify conformance to the agreed JSON contract. Do not maintain a second handwritten runtime schema or assume the provider enforces it.

## 🔄 Runtime interaction

### 🎙️ Interpret speech

```mermaid
sequenceDiagram
    participant S as ⚙️ Interaction Service
    participant M as 🧠 Speech Model
    participant P as ☁️ External Provider

    S->>M: interpret(user_input, context)
    M->>P: System instruction + User input + Context
    P-->>M: Provider response
    M->>M: Validate and map response
    M-->>S: TurnAnswer
```

### 🔊 Generate speech

```mermaid
sequenceDiagram
    participant S as ⚙️ Interaction Service
    participant M as 🧠 Speech Model
    participant P as ☁️ External Provider

    S->>M: speak(text, language)
    M->>P: Text + Language + Configured voice
    P-->>M: Audio response
    M->>M: Validate and extract audio
    M-->>S: SpokenAudio
```

### ⚠️ Provider failure

```mermaid
sequenceDiagram
    participant S as ⚙️ Interaction Service
    participant M as 🧠 Speech Model
    participant P as ☁️ External Provider

    S->>M: interpret() or speak()
    M->>P: Request
    P-->>M: Failure or invalid response
    M-->>S: SpeechModelError
```

The provider adapter translates between the Speech Model contract and the external provider's protocol.

[OpenAI API reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

## 🧪 Scripted stub

☁️ `openai`: Real provider · 🧪 `stub`: Scripted responses

Select the implementation through `SAJELLY_SPEECH_MODEL` at startup. The stub returns configured replies, audio or failures and records requests for verification.

## ⚙️ Configuration

| Environment variable | Default |
| --- | --- |
| `SAJELLY_SPEECH_MODEL` | `openai` |
| `OPENAI_API_KEY` | Required for OpenAI |
| `SAJELLY_OPENAI_MODEL` | `gpt-audio-1.5` |
| `SAJELLY_OPENAI_VOICE` | `coral` |
| `SAJELLY_OPENAI_TIMEOUT_SECONDS` | 60 |

Invalid configuration prevents application startup.

## ⚠️ Failures

| Error | Cause | Recovery |
| --- | --- | --- |
| `SpeechModelInputError` | Invalid input | Correct the input. |
| `SpeechModelError` | Provider unavailable, timeout or unusable response | Retry the operation. |
| `SpeechModelNotConfigured` | Invalid configuration | Correct configuration and restart. |

A clarification question is a successful model response, not a failure.

## 📁 Physical structure

`backend/src/speech_entry/`

| Module | Responsibility |
| --- | --- |
| `speech_model.py` | Interface and associated data contracts. |
| `sale_model.py` | Customer and sale data models. |
| `openai_speech_model.py` | OpenAI provider adapter. |
| `stub_speech_model.py` | Scripted Speech Model. |
| `settings.py` | Configuration and validation. |
