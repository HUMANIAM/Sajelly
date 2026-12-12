# 🤝 Handover

Write one handover in the activity folder. The published review, including a GitHub PR, presents that document. Follow the [writing guide](../guides/writing_guide.md). Link knowledge rather than repeat it.

## 🤝 Contribution

👤 **Author:** [Name](AUTHOR_LINK)  
🧭 **Zorba:** [Role](ROLE_LINK)  
⚙️ **Assistant:** [Assistant](ASSISTANT_LINK)

## 🎯 Why

Explain the goal in one sentence.

**Intent:** [Approved intent](INTENT_LINK)  
**Task:** [Task and Definition of Done](TASK_LINK)

## 📦 What

Walk the reviewer through the contribution. Link the changed artifacts in reading order, grouped by capability.

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| Capability name | **🤖 AI assistant** or **📁 Project**<br>What changed.<br>🟡 [Relative file path](ARTIFACT_LINK) |

**Depends on:** [Prerequisite](DEPENDENCY_LINK) or none.

## ❓ Open questions

Follow the [engineering questions guide](../guides/engineering_questions.md). Link existing decisions; ask only what remains unresolved. Include evidence and a recommendation. Omit this section when nothing is open.

| Question | Ask whom? | Answer |
|---|---|---|
| Question with context | Responsible role | |

## 🔍 Self-review

Check the [task's Definition of Done](../../product-backlog/task_template.md) for this contribution. Include only work in its scope. Keep checks short and link evidence.

- ✅ Intent and task agreed.
- ✅ Outcome delivered and verified (task-specific checks).
- ✅ [Contribution guide](README.md) followed.
- ✅ Applicable quality gates passed.

Use ❌ for failed checks and ⚪ for unverified checks. Explain the reason and next action. Record unresolved decisions under Open questions. Report current gate results in the published handover. Self-review is not independent approval.

## 🚦 Quality gates

Follow the [quality gate contract](../guides/quality_gates.md). Link evidence to the tested revision. Report failures and unverified checks.

The persisted handover records available evidence. The published review shows current CI results without another source commit. Link each expected job, or its run if unavailable. Keep all four groups; skipped and cancelled checks are not passes.

<details>
<summary>🔴 Failed (N)</summary>

- [Job](JOB_LINK): finding, evidence and next action.

</details>

<details>
<summary>⚪ Pending (N)</summary>

- [Job](JOB_LINK)

</details>

<details>
<summary>🔵 Running (N)</summary>

- [Job](JOB_LINK)

</details>

<details>
<summary>🟢 Passed (N)</summary>

- [Job](JOB_LINK)

</details>

## 🔗 Review

Link the published review in the activity handover when known. In the published view, link to the persisted **🧭 Zorba handover** before sign-off.

Sign-off: [Assistant](ASSISTANT_LINK) (Zorba, role)
