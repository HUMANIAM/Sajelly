# TASK-XXX — Task name

| | |
|---|---|
| 👤 Contributor | Name |
| 📅 Created | YYYY-MM-DD |
| 🚦 Status | ⚪ Planned / 🟡 In progress / 🔎 In review / ✅ Done |
| 🎯 Epic | [Epic name](EPIC_URL) |
| 📚 Inputs | [Relevant authoritative artifacts](INPUT_URL) |
| 🔗 Depends on | [Task](TASK_URL) or None |
| 📦 PR | [PR](PR_URL) or Not yet created |

## 🎯 Outcome

Describe the expected outcome clearly and concisely.

Use the Inputs field to link the authoritative artifacts needed for this task, including existing knowledge. Dependencies identify prerequisite tasks, not inputs.

Include only what is relevant to the task.

**Example:** Implement and verify the Speech Model according to its [requirements](../docs/requirements/speech_model.md), [low-level design](../backend/docs/design/speech_model.md) and [test design (PR #174)](https://github.com/HUMANIAM/WebAcademy/pull/174).

## 📋 Plan

Describe the steps needed to achieve the outcome. Omit when the outcome is sufficient.

## ✅ Definition of Done

Keep the common checks in this order. Insert task-specific conditions between the opening and closing checks.

- [ ] [Contribution guide](../ai_assistant/contribution/README.md) followed.
- [ ] Applicable [quality gates](../ai_assistant/guides/quality_gates.md) passed.
- [ ] Handover clear and reviewable.
- [ ] Intent and task agreed.

<Task-specific completion conditions>

- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.

Use these check states:

| Markdown | Meaning |
|---|---|
| `- [x] Condition` | ✅ Satisfied |
| `- [ ] Condition` | ⚪ Pending or not assessed |
| `- [ ] Condition ❌ Reason` | ❌ Assessed and not satisfied |
| `- [x] ~~Condition~~ (N/A: reason)` | Not applicable, with justification; not a pass |

Failed, cancelled or skipped applicable quality gates are not satisfied. Do not mark them as N/A.

Keep the checklist current; link the PR instead of repeating its changeset. Apply the [shared engineering contract](../ai_assistant/roles/engineering_activity.md#shared-engineering-contract).
