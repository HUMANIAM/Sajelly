# 🧠 Speech Model

The Speech Model understands spoken information and generates speech from supplied text.

## 🧩 Component

| Property | Description |
| --- | --- |
| Input audio | WAV, 16-bit PCM, mono, 24 kHz. |
| Output audio | MP3. |
| Context | Current note and previous reply, when available. |
| State | Stateless. |

## 🎯 Capabilities

| Capability | Input | Output |
| --- | --- | --- |
| Understand speech | Audio, locale and conversation context. | Reply and optional whole proposed note. |
| Generate speech | Text and configured voice. | Spoken audio. |

## 🔌 Implementations

```mermaid
flowchart TD
    M["🧠 Speech Model"]
    M --> O["OpenAI Adapter"]
    M --> S["🧪 Scripted Stub"]
    O --> P["☁️ gpt-audio-1.5"]
```

Both implementations expose the same component contract.

## 🛡️ Boundaries

The Speech Model validates response structure, preserves stated amounts even when financially invalid, and distinguishes technical failure from successful clarification. Speech generation faithfully speaks supplied text without rewriting it. The caller owns conversation state.

## 📚 References

- [Requirements: Speech Model](../requirements/speech_model.md)
- [ADR: One Speech Model understands and speaks](adrs/voice-invocation/single-audio-model.md)
- [ADR: Provider invocation outside business authority](adrs/voice-invocation/provider-boundaries.md)
- [Backend low-level design](../../backend/docs/design/README.md) (pending refinement).
