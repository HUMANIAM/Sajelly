# 🧭 Engineering Activity

An engineering activity turns an approved intent into an engineering outcome. It can contain several tasks and contributions.

## Shared engineering contract

Every role follows this contract and the [shared engineering principles](../README.md#shared-engineering-principles).

| Step | Artifact |
|---|---|
| 🌱 Agree on the goal | [Intent](intent_clarification.md) |
| 📋 Plan the work | [Task and Definition of Done](../../product-backlog/task_template.md) |
| ⚙️ Carry out the work | [Workflow and roles](../workflow/README.md) |
| 🤝 Share the contribution | [Handover](../contribution/handover.md) |
| 🔍 Assess the outcome | [Review](reviewer.md) |

## Activity contract

Keep the activity under `activities/<category>/<name>/`.

- Reuse the approved intent. Define the outcome, scope and completion conditions in the task or activity.
- Update the artifacts that own the knowledge, following the [documentation guide](../guides/documentation.md).
- Every contributing role persists its handover in the activity folder. The published review presents that document with current verification evidence.
- Authors self-review against the same assessment standard as reviewers. Report gaps and blockers before requesting independent review.

An activity may also record a justified decision not to proceed.

## Activity categories

| Category | Purpose |
|---|---|
| `feature` | Add or change a capability. |
| `bug_fix` | Correct unintended behavior. |
| `host_fix` | Correct hosting or environment issues. |
| `refactor` | Improve structure without changing behavior. |
| `doc` | Improve documentation or durable knowledge. |
| `test` | Improve tests or verification evidence. |
| `chore` | Maintain tooling, dependencies or the repository. |
| `review` | Assess a contribution and agree on findings. |
| `release` | Prepare and publish a version of the software. |
| `deploy` | Install or update a version in a target environment. |

Choose the category that matches the activity. Classify each commit by its own purpose using the [commit guide](../contribution/git.md#-commit).
