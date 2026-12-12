## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="../../../assets/zorba.svg" width="20" height="20" alt="🧭"> **Zorba:** [Menna · Tester](../../../roles/testing.md)  
⚙️ **Assistant:** [Codex](https://developers.openai.com/codex/) (test design), [ChatGPT](https://chatgpt.com/) (fixture refinement and review navigation)

## 🎯 Why

Agree on how to verify the Speech Model before realization.

**Intent:** [Speech Model](intent.md)  
**Task:** [TASK-024 and Definition of Done](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md)

## 📦 What

Review the requirements, follow each test ID to its case, and use the acceptance condition link to return. The [acceptance JSON](../../../../backend/test/data/voice_entry/speech_model.json) mirrors the agreed [draft contract](../../../../backend/docs/design/speech_model.md#data-model-relationships).

| Capability | Change |
|---|---|
| 🧪 Test design | **🤖 AI assistant**<br>18 behavior cases and 6 component and integration cases; partial information verifies missing fields remain unspecified.<br>🟢 [verification-report.md](verification-report.md) |
| 📋 Requirement coverage | **📁 Project**<br>Link acceptance conditions to test cases and structured fixtures.<br>🟡 [docs/requirements/speech_model.md](../../../../docs/requirements/speech_model.md)<br>🟡 [docs/requirements/voice_interaction.md](../../../../docs/requirements/voice_interaction.md) |
| 🎙️ Acceptance data | **📁 Project**<br>Move all test data from the product backlog to the shared backend test data folder. Preserve the recordings and original experiment data.<br>🟢 [speech_model.json](../../../../backend/test/data/voice_entry/speech_model.json)<br>🟢 [speech_model.schema.json](../../../../backend/test/data/voice_entry/speech_model.schema.json)<br>🟡 [Shared test data](../../../../backend/test/data/) (moved from product backlog)<br>🟡 [Experiment guide](../interaction-layer/experiments/README.md) and [evaluator](../interaction-layer/experiments/evaluate.py) (updated data path) |
| 📋 Task clarity | **📁 Project**<br>Link the task outcome to its contracts; guide future tasks to reference relevant knowledge.<br>🟡 [TASK-024](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md)<br>🟡 [Task template](../../../../product-backlog/task_template.md) |
| 🔎 Review communication | **🤖 AI assistant**<br>Put the verdict first and make findings concrete and actionable.<br>🟡 [Reviewer role](../../../roles/reviewer.md) |
| 📐 Typed contract | **📁 Project**<br>Validate JSON at the adapter boundary using the agreed data contract.<br>🟡 [backend/docs/design/speech_model.md](../../../../backend/docs/design/speech_model.md#json-contract) |

**Review path:** [Understand speech](../../../../docs/requirements/speech_model.md#speech-model-001--understand-speech) · [Generate speech](../../../../docs/requirements/speech_model.md#speech-model-002--generate-speech) · [Component contracts](verification-report.md#component-and-integration-checks)

**Depends On:** [#162: Speech Model design](https://github.com/HUMANIAM/WebAcademy/pull/162) (merged).

## 🔍 Self-review

- ✅ [Intent](intent.md) and [task](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md) linked; this PR covers test design only.
- ✅ All 16 acceptance conditions link to their 18 behavior cases; every behavior case links back.
- ✅ All 23 existing case IDs preserved; added one JSON validation case and clarified partial-information expectations.
- ✅ Four fixtures mirror the draft schema; original recordings, product strings and numeric values preserved.
- ✅ Entire test data folder moved to `backend/test/data/`; existing fixture references updated.
- ✅ JSON Schema validated with Draft 2020-12: all four fixtures pass; seven valid replies accepted, six invalid replies rejected; malformed JSON rejected by the parser. Checked exact schema and fixture blobs.
- ⚪ Runtime schema enforcement and adapter rejection tests planned; not implemented.
- ⚪ Fixture accuracy (including stated amounts) awaits execution; no recording was rechecked in this revision.
- ⚪ Independent assessment and execution not completed. Financial clarification is [deferred](analysis.md); the selected model and voice are specified in [design](../../../../backend/docs/design/speech_model.md#-configuration).
- ⚪ Actual model accuracy, speech fidelity and failure behavior remain unverified.

## 🚦 Quality gates

[Quality gate contract](../../../guides/quality_gates.md) · [Live checks](https://github.com/HUMANIAM/WebAcademy/pull/174/checks)

Last observed evidence: [5 failed jobs](https://github.com/HUMANIAM/WebAcademy/actions/runs/49000307297) on `806de87`. Contributor reports a billing issue; job logs unavailable, cause not independently verified. Rerun after resolution. The published review shows current results.

## 🔗 Review

[PR #174](https://github.com/HUMANIAM/WebAcademy/pull/174) · [Review cycle 1](https://github.com/HUMANIAM/WebAcademy/pull/174#issuecomment-7655966093)

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, Tester)
