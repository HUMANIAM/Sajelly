# Speech Model — Architecture

| Field | Value |
|---|---|
| Role | Architect Engineer |
| Creation date | 2026-12-11 |

## 🎯 Contribution

Refined the existing architecture for [TASK-023](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-023-speech-model-design.md) using the [approved intent](intent.md), [system analysis](analysis.md) and [Speech Model requirements](../../../../docs/requirements/speech_model.md).

Keep the Speech Model provider-neutral and stateless from Sajelly's perspective. Its OpenAI adapter and scripted stub are interchangeable implementations. The caller owns context and state; Sajelly owns validation and confirmation. Preserve stated amounts, even when invalid. A clarification without a proposed note retains the current note.

## 🤝 Handover to Designer

Recover the relevant contracts from [closed PR #127](https://github.com/HUMANIAM/WebAcademy/pull/127) at [4e2decc](https://github.com/HUMANIAM/WebAcademy/tree/4e2decc0b232cddda6fb54c79adacb86ca5a085c/Sajelly/backend/src/speech_entry), including the implemented scripted stub and provider interface/adapter skeleton. Align them with the current requirements rather than reintroducing the entire PR.

Use Speech Model terminology for interfaces, adapters, settings and failures. Define the concrete request/response, structured note and stated-amount representation, voice configuration, usable output and error contracts in low-level design. Keep the existing decoder boundary. The stub's scripted responses and request recording can be reused; its placeholder audio is not evidence of playable speech.

Test design, executable changes, provider evaluation, privacy and access control are outside this architecture commit. Full clarification and recovery remain deferred.

## 📦 Engineering artifacts

- [System architecture](../../../../docs/architecture/README.md)
- [Audio Decoder](../../../../docs/architecture/audio_decoder.md)
- [Speech Model](../../../../docs/architecture/speech_model.md)
- [Interaction Service](../../../../docs/architecture/interaction_service.md)
- [Speech Model ADR](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md)
- [Provider boundaries](../../../../docs/architecture/adrs/voice-invocation/provider-boundaries.md)

## 🔗 PR

Architecture refinement is in [PR #160](https://github.com/HUMANIAM/WebAcademy/pull/160). The contributor accepted the architecture subject to the final diagram-label corrections. Low-level design follows in a separate PR under TASK-023 after #160 merges. Independent agent review was not performed.
