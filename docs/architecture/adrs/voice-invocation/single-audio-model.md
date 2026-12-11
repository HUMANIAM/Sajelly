# One Speech Model understands and speaks

**Status:** Accepted on 2026-11-30; amendment proposed on 2026-12-11.

**Context:** A multi-model transcription, interpretation and speech pipeline matched none of four recorded fixtures exactly. Sajelly needs one replaceable speech capability.

## Decision

Use one provider-neutral [Speech Model](../../speech_model.md) contract with speech understanding and generation. Select OpenAI as the first provider; provide a scripted stub for operation without external calls. Use separate understanding and generation requests; generate audio only when requested. A successful understanding response carries a reply and an optional whole note.

## Rationale and consequences

One provider avoids the intermediate transcription pipeline. Function calling permits structured notes but does not guarantee their correctness; strict structured output was unavailable in the selected provider. Combined interpretation and synthesis with function calling was not demonstrated. The adapter checks response structure; the application owns financial validation.

The real provider's extraction accuracy and speech fidelity still need verification. Exact provider configuration and protocol details belong to low-level design.

[Requirements](../../../requirements/speech_model.md) · [Provider boundary](provider-boundaries.md)
