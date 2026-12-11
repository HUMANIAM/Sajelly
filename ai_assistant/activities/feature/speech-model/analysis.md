# Speech Model — System Analysis

| Field | Value |
|---|---|
| Role | System Analyst — Ibrahim, assisted by ChatGPT |
| Creation date | 2026-12-11 |

## 🎯 Contribution

Defined requirements and acceptance criteria for understanding speech and generating speech. No product change.

## 🤝 Handover to Architect

Design how these two capabilities fit into Sajelly.

- **Information contract:** Revisit the [Note](../../../../backend/src/speech_entry/proposal.py) and [audio-model ADR](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md). Preserve understood information, even invalid amounts or currencies. Distinguish invalid financial data from technical failures. Align customer fields and stated balances with CUST-001, SALE-002 and SALE-003.
- **Financial validation:** Design how the model communicates validation results. Sajelly owns the financial rules; the model does not.
- **Speech:** Define supported voices and the audio contract.

Keep the [approved milestone scope](../../../../product-backlog/epics/EPIC-002-interaction-layer/README.md#first-slice-product-scope). Raise any required scope expansion before implementation. Confirmation remains acknowledgment only.

**Reference:** [Google Conversation Design — Error handling](https://developers.google.com/assistant/conversation-design/errors). Keep this reference in the design documentation; consider linking it from the Sajelly README.

**For the Tester:** Evaluate real-model behavior separately from adapter tests. Complete the four recording fixtures' expected customer fields and product comparison rules.

## 📦 Engineering artifacts

- [MODEL-001 — Understand Speech](../../../../docs/requirements/speech_model.md#-model-001--understand-speech)
- [MODEL-002 — Generate Speech](../../../../docs/requirements/speech_model.md#-model-002--generate-speech)

## 🔗 PR

[#135](https://github.com/HUMANIAM/WebAcademy/pull/135) — Contributor approved on 2026-12-11; independent review pending.
