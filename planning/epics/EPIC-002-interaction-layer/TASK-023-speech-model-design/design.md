# Speech Model: Low-Level Design

**Role:** Senenmut (Designer) · **Date:** 2026-12-11

## 🤝 Handover

[Speech Model design](../../../../backend/docs/design/speech_model.md) is the owning contract. The contributor reviewed the class diagrams, runtime interactions, stub, configuration, failures and physical structure in conversation.

For TASK-024:

- Reuse the [#127 stub and contracts](https://github.com/HUMANIAM/Sajelly/tree/c0a49e01b376a011dc6fa985acc402e6defcccbc/backend/src/speech_entry). Keep the existing decoder and recording policy; do not recover old persistence tables.
- Keep provider mechanics inside the adapter. Evaluate the proposed single-response `return_answer` envelope for interpretation, lossless Decimal mapping and playable MP3. Verify model/voice compatibility and speech fidelity with the real provider before claiming support. No automatic retries in the initial slice.
- Preserve the existing localized error contract and caller cancellation. Test invalid input, malformed provider responses and the scripted stub's request observation and interruption callback.
- Spoken currency conflicts and the later financial clarification workflow remain for the Analyst.

The [requirements](../../../../docs/requirements/speech_model.md) and [architecture](../../../../docs/architecture/speech_model.md) remain unchanged. Other component designs and realization are separate tasks.

## 🔗 Review

[#162](https://github.com/HUMANIAM/Sajelly/commit/c18f0399b3410cdff5386658fcdbf5c8ceb227af): final contributor review and independent review pending. Mermaid rendering and runtime behavior have not been verified.
