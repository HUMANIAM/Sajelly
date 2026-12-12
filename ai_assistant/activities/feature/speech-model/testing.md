## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="../../../assets/zorba.svg" width="20" height="20" alt="🧭"> **Zorba:** [Menna · Tester](../../../roles/testing.md)  
⚙️ **Assistant:** [Codex](https://developers.openai.com/codex/) (test design), [ChatGPT](https://chatgpt.com/) (review navigation)

## 🎯 Why

Agree on how to verify the Speech Model before realization.

**Intent:** [Speech Model](intent.md)  
**Task:** [TASK-024 and Definition of Done](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md)

## 📦 What

Review the requirements first. Follow a test ID to its case, then use the acceptance condition link to return to the requirement.

| Capability | Change |
|---|---|
| 🧪 Test design | **🤖 AI assistant**<br>18 behavior cases and 5 component and integration cases.<br>🟢 [verification-report.md](verification-report.md) |
| 📋 Requirement coverage | **📁 Project**<br>Link each acceptance condition to its test cases.<br>🟡 [docs/requirements/speech_model.md](../../../../docs/requirements/speech_model.md) |

**Review path:** [Understand speech](../../../../docs/requirements/speech_model.md#speech-model-001--understand-speech) · [Generate speech](../../../../docs/requirements/speech_model.md#speech-model-002--generate-speech) · [Component contracts](verification-report.md#component-and-integration-checks)

**Depends on:** [#162: Speech Model design](https://github.com/HUMANIAM/WebAcademy/pull/162) (merged).

## ❓ Open question

The [four acceptance fixtures](../../../../product-backlog/data/voice_entry/audio_transcript.json) store full names. [CUST-001](../../../../docs/requirements/customers.md#cust-001--customer-information) defines separate name fields. [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer) requires agreed expected fields and product comparisons.

For example, I propose interpreting الحج وائل أبو عبية as first name وائل, last name أبو عبية, identifying note الحج, and no middle name.

| Question | Ask whom? | Answer |
|---|---|---|
| Can we agree the structured expected values and permitted product comparisons for all four fixtures? See [TC-SPEECH-MODEL-001-003](verification-report.md#tc-speech-model-001-003). | [System Analyst](../../../roles/analysis.md) | |

## 🔍 Self-review

- ✅ [Intent](intent.md) and [task](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md) linked; this PR covers test design only.
- ✅ All 16 acceptance conditions link to their 18 behavior cases; every behavior case links back.
- ✅ All 23 case IDs preserved; requirements and test expectations unchanged by this revision.
- ✅ Existing fixtures reused; their structured expected values remain open.
- ⚪ Independent assessment and execution not completed. Financial clarification is [deferred](analysis.md); the selected model and voice are specified in [design](../../../../backend/docs/design/speech_model.md#-configuration).
- ⚪ Actual model accuracy, speech fidelity and failure behavior remain unverified.

## 🚦 Quality gates

[Quality gate contract](../../../guides/quality_gates.md) · [Live checks](https://github.com/HUMANIAM/WebAcademy/pull/174/checks)

Last observed evidence: [5 failed jobs](https://github.com/HUMANIAM/WebAcademy/actions/runs/48983192381) on `4a9865e`. Causes unverified. The published review shows results for the current revision.

## 🔗 Review

[PR #174](https://github.com/HUMANIAM/WebAcademy/pull/174)

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, Tester)
