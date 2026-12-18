## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="20" height="20" alt="🧭"> **Zorba:** [Zorba](https://github.com/HUMANIAM/Sajelly/blob/3a87fd6213a0a62f8a0d97157de09f35ff43c27b/ai_assistant/roles/zorba.md)  
⚙️ **Assistant:** [ChatGPT](https://chatgpt.com/)

## 🎯 Why

Integrate reusable improvements separately from Speech Model test design.

**Intent:** [Separate reusable improvements](intent.md)  
**Task:** [Outcome and Definition of Done](task.md)

## 📦 What

| Capability | Change |
|---|---|
| 📁 Shared test data | **📁 Project**<br>Move eight existing files without changing contents. Update existing references.<br>🟡 [backend/test/data](../../../backend/test/data)<br>🟡 [Speech Model requirements](../../../docs/requirements/speech_model.md), [voice interaction requirements](../../../docs/requirements/voice_interaction.md)<br>🟡 [Experiment guide](../../epics/EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments/README.md), [evaluator](../../epics/EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments/evaluate.py) |
| 🔎 Review communication | **🤖 AI assistant**<br>Verdict first; concise, actionable findings.<br>🟡 [Reviewer](https://github.com/HUMANIAM/Zorba/blob/main/roles/reviewer.md) |
| 📋 Completion checks | **🤖 AI assistant**<br>Clear task outcomes, common Definition of Done, scope-specific self-review.<br>🟡 [Task template](../../templates/task.md), [Handover](https://github.com/HUMANIAM/Zorba/blob/main/contribution/handover.md) |

**Depends On:** none.

## 🔍 Self-review

- ✅ Eight existing data files preserved byte for byte; source folder removed.
- ✅ Existing data references updated; no new Speech Model test cases or contract changes included.
- ✅ Reusable guidance extracted from the reviewed contribution. The example links to PR #174 while its test design is pending.
- ✅ Assignee, labels and milestone set; handover persisted.
- ⚪ Quality gates pending for the published revision.

## 🚦 Quality gates

[Quality gate contract](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md). Last observed parent contribution: five failed gates; contributor reports billing issue, cause not independently verified. Current gates appear in the published PR.

## 🔗 Review

[PR #178](https://github.com/HUMANIAM/Sajelly/commit/7cc1cf27c16df8af50548f19c898d248c5e72b07). Extracted from [PR #174](https://github.com/HUMANIAM/Sajelly/commit/38d9a2637785e18e5f6ffe57382b0f232a8bc0d2).

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, contributor)
