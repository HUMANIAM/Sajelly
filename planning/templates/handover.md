# 🤝 Handover

Use the project’s registered workspace and handover format. The example below is an optional default. Publish the saved handover as the PR description. Follow the [writing guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/writing_guide.md) and link to existing knowledge.

## 🤝 Contribution

👤 **Author:** [Name](AUTHOR_LINK)  
<img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="20" height="20" alt="🧭"> **Zorba:** [Role](ROLE_LINK)  
⚙️ **Assistant:** [Assistant](ASSISTANT_LINK)

The author is the human owner. Link Zorba to the actual engineering role exercised and identify the assistant separately. Resolve the icon path for the saved handover; in the published PR use the revision-pinned blob URL with `?raw=true`.

## 🎯 Why

Explain the goal in one sentence.

**Intent:** [Approved intent](INTENT_LINK)

## 📦 What

**Task:** [Task and Definition of Done](TASK_LINK)

Walk the reviewer through the contribution. Link the changed artifacts in reading order, grouped by capability.

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| Capability name | <img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="20" height="20" alt="🧭"> **AI assistant** or **📁 Project**<br>What changed.<br>🟡 [Relative file path](ARTIFACT_LINK) |

**Depends on:** [Prerequisite](DEPENDENCY_LINK) or none.

## ❓ Open questions

Follow the [engineering questions guide](https://github.com/HUMANIAM/Zorba/blob/main/guides/engineering_questions.md). Ask for confirmation of unresolved decisions, including assumptions acted on in [auto mode](https://github.com/HUMANIAM/Zorba/blob/main/README.md#execution-modes). Say what you assumed, what you did and ask whether that is what the owner wants. Include relevant evidence and omit this section when nothing is open.

| Question | Ask whom? | Answer |
|---|---|---|
| I assumed … and did … . Is this what you want? | Author or responsible role | |

## ✅ Definition of Done

Present the task's complete checklist in the same order, wording and checked state. Resolve links for the published revision. Keep the task authoritative.

Publish [self-review](https://github.com/HUMANIAM/Zorba/blob/main/roles/reviewer.md#review-format) findings separately in one PR comment; update its current assessment and preserve review history. Do not duplicate findings or open questions in the handover.

## 🚦 Quality gates

Follow the [project quality gates](../../README.md#quality-gates) and [Merer’s verification guidance](https://github.com/HUMANIAM/Zorba/blob/main/roles/devops.md#-verification-and-delivery). Link evidence to the tested revision. Report failures and unverified checks.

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

Link the published PR, self-review and review tracker when known. In the published view, link to the persisted **🧭 Zorba handover** before sign-off.

Sign-off: [Assistant](ASSISTANT_LINK) (Zorba, role)
