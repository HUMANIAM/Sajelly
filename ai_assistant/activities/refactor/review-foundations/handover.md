## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="../../../assets/zorba.svg" width="20" height="20" alt="🧭"> **Zorba:** [Zorba](https://github.com/HUMANIAM/WebAcademy/blob/b05eebd16faa8ccef119792659198eb7689cec40/Sajelly/ai_assistant/roles/zorba.md)  
⚙️ **Assistant:** [ChatGPT](https://chatgpt.com/)

## 🎯 Why

Integrate reusable improvements separately from Speech Model test design.

**Intent:** [Separate reusable improvements](intent.md)  
**Task:** [Outcome and Definition of Done](task.md)

## 📦 What

| Capability | Change |
|---|---|
| 📁 Shared test data | **📁 Project**<br>Move eight existing files without changing contents. Update existing references.<br>🟡 [backend/test/data](../../../../backend/test/data/)<br>🟡 [Speech Model requirements](../../../../docs/requirements/speech_model.md), [voice interaction requirements](../../../../docs/requirements/voice_interaction.md)<br>🟡 [Experiment guide](../../../../planning/epics/EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments/README.md), [evaluator](../../../../planning/epics/EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments/evaluate.py) |
| 🔎 Review communication | **🤖 AI assistant**<br>Verdict first; concise, actionable findings.<br>🟡 [Reviewer](../../../roles/reviewer.md) |
| 📋 Completion checks | **🤖 AI assistant**<br>Clear task outcomes, common Definition of Done, scope-specific self-review.<br>🟡 [Task template](../../../../planning/templates/task.md), [Handover](../../../contribution/handover.md) |

**Depends On:** none.

## 🔍 Self-review

- ✅ Eight existing data files preserved byte for byte; source folder removed.
- ✅ Existing data references updated; no new Speech Model test cases or contract changes included.
- ✅ Reusable guidance extracted from the reviewed contribution. The example links to PR #174 while its test design is pending.
- ✅ Assignee, labels and milestone set; handover persisted.
- ⚪ Quality gates pending for the published revision.

## 🚦 Quality gates

[Quality gate contract](https://github.com/HUMANIAM/WebAcademy/blob/3fc75cca7c44f29cbf262dacb42143679f9af859/Sajelly/ai_assistant/guides/quality_gates.md). Last observed parent contribution: five failed gates; contributor reports billing issue, cause not independently verified. Current gates appear in the published PR.

## 🔗 Review

[PR #178](https://github.com/HUMANIAM/WebAcademy/pull/178). Extracted from [PR #174](https://github.com/HUMANIAM/WebAcademy/pull/174).

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, contributor)
