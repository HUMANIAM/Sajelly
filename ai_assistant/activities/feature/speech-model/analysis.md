# Speech Model — System Analysis

**Contributor:** Ibrahim · **Role:** System Analyst · **Date:** 2026-12-11

## 🎯 Contribution

Defined [MODEL-001 and MODEL-002](../../../../docs/requirements/speech_model.md), and [privacy requirements](../../../../docs/requirements/privacy.md) following the contributor's new product decision.

## 🎯 Milestone

Follow the [epic scope](../../../../product-backlog/epics/EPIC-002-interaction-layer/README.md#first-slice-product-scope).

| Now | Later |
|---|---|
| Interpret one customer's decoded speech; preserve stated details | Full missing/invalid financial detail resolution (SPEECH-004 / VOICE-002, VOICE-004) |
| Use current note and previous reply for spoken corrections; no proposal when unchanged | Typed correction and cross-session resume |
| Return review reply and speak supplied text on request | Structured issue list |
| Report model failures without successful result or note mutation | VOICE-006 retry, preservation and durable recovery |
| Acknowledge only; no ledger persistence | DRAFT-005 actual confirmation and ledger |
| Synthetic recordings only | Real-data use: ACCESS-001, PRIVACY-001 and provider disclosure in PRIVACY-002 |

## 🤝 Handover to Architect

- Align the existing [Note](../../../../backend/src/speech_entry/proposal.py) and [provider ADR](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md) with the requirements. The note may contain invalid stated amounts; distinguish those from malformed provider results. Current note and previous reply are context; no proposed note means keep the existing note.
- Sajelly owns financial validation; the model communicates supplied findings when that workflow is realized. Do not pull full clarification or recovery into this slice.
- Use **Speech Model** as the capability name. Update implementation/ADR terminology as part of design, not by renaming unrelated code in planning. Define voice/configuration and decoded WAV contract.
- Keep this slice synthetic-only. Before real-data release, implement access and agreement together; tests of that release accept the agreement normally. No bypass flag is needed. Verify lawful basis, notices, legal obligations, transfers, and provider terms/account retention; design protection in transit, at rest and in logs. Current OpenAI references: [data controls](https://developers.openai.com/api/docs/guides/your-data), [DPA](https://openai.com/policies/data-processing-addendum/).
- Tester: approve the four fixtures' expected fields and product comparisons; assess real-model replies and spoken fidelity separately from adapter checks.

**Reference:** [Google Conversation Design — Error handling](https://developers.google.com/assistant/conversation-design/errors).

## 🔗 Review

[#135](https://github.com/HUMANIAM/WebAcademy/pull/135) · [Claude's findings](https://github.com/HUMANIAM/WebAcademy/pull/135#issuecomment-7605310744). [Rereview](https://github.com/HUMANIAM/WebAcademy/pull/135#issuecomment-7612631193) closed the original findings. Proposed agreement/access milestone and removal of the test bypass await contributor acceptance.
