# Engineering Activity

## Communication

Use Zorba's [Intent Clarification component](intent_clarification.md) to clarify the contributor's activity and record it under the [shared Intent Guide](../guides/intent.md), using the contract below. Specialists supply the relevant facts and references. Follow the [writing guide](../guides/writing_guide.md) for clear communication and the [Engineering Questions Guide](../guides/engineering_questions.md) for unclear, missing, or conflicting information.

## Responsibility

An Engineering Activity describes a piece of engineering work using the
[activity description table](#activity-contract): why it matters, what it
includes, the expected outcome, and how completion can be established.
It supports feature implementation, bug fixes, quality setup, documentation,
refactoring, operations, and other engineering work.

Any engineering specialist can describe and carry forward an activity.
Tasks, commits, and PRs realize its outcome; one activity can require several
focused changesets. An activity category does not force every commit to use the
same intention: feature implementation can produce doc, feature, and test commits,
as defined in the [activity categories](#activity-categories).

## Activity categories

Use one of these categories to describe an engineering activity.

| Category | Intention |
| --- | --- |
| **`host_fix`** | Correct a problem in hosting, deployment, infrastructure, a runtime environment, or environment-specific configuration without changing the intended product behavior. |
| **`bug_fix`** | Correct observable software behavior that does not meet its accepted requirement or intended outcome. |
| **`feature`** | Add or intentionally change a user-facing or system capability. |
| **`doc`** | Add, correct, or clarify documentation or durable project knowledge without changing executable behavior. |
| **`refactor`** | Improve internal structure or maintainability without intentionally changing observable behavior. |
| **`chore`** | Perform repository or engineering maintenance that does not fit another intention, such as dependency, tooling, or housekeeping work. |
| **`test`** | Add or improve tests, fixtures, test tooling, or verification evidence without intentionally changing production behavior. |

## Activity contract

Describe the activity using this contract. Use the field names
as section headings in table order. Include required fields and any applicable
conditional fields. Keep unknown facts explicit; do not invent answers to fill a
field. The example below illustrates the contract and does not add requirements.

| Field | What it tells the reader | Required | Generation guidance |
| --- | --- | --- | --- |
| **Intent** | Who is asking for what, and why it matters. | Yes | Preserve the initiating request and its reason. Describe the need without inventing a solution. |
| **Category** | The kind of engineering activity. | Yes | Select exactly one value from the finite set of [activity categories](#activity-categories). Classify the requested activity; individual commits use the intention matching their own outcome. |
| **Expected outcome** | What should be different when the activity is finished. | Yes | State the observable result of the requested activity. |
| **Scope** | What this activity includes and excludes. | When boundaries need clarification | Name the included work and relevant exclusions. Preserve unresolved boundaries as open questions. |
| **Completion conditions** | What observable result would demonstrate completion. | Yes | Describe the evidence needed to establish the expected outcome. Keep future checks distinct from executed results. |
| **Open questions** | Missing information that needs investigation or clarification. | When unknowns remain | State the unknown and what must be established. Do not silently convert an assumption into a fact. |
| **References** | Supporting project context. | When sources are available | Link relevant supplied or verified issues, documentation, code, tests, or discussions. Do not fabricate links. |
| **Changeset intentions** | The activity's intended repository changes. | Yes | State the intended change scope, or that no repository change is expected. Reference a delivery plan when applicable. |

Engineers plan and deliver the activity's changes under the
[commit guide](../guides/git_commit_guide.md#changeset-intentions) and
[PR guide](../guides/pr_description_guide.md#reviewable-changesets).

## Example — Duplicate payment

*Illustrative example, not an approved Sajelly activity.*

### Intent

A seller using Sajelly has reported that one confirmed payment sometimes appears twice. Incorrect balances make the ledger unreliable.

### Category

`bug_fix`

### Expected outcome

A single confirmed payment is recorded once, including when a request is retried.

### Scope

Investigate the payment confirmation and recording path. Do not redesign unrelated customer features.

### Completion conditions

Demonstrate the duplicate-payment failure, implement a correction, add a regression test, and record the verification result.

### Open questions

What action triggers duplication? Unknown; investigation required.

### References

The triggering issue and relevant implementation/tests have not been supplied. Obtain these sources during investigation.

### Changeset intentions

A focused payment-recording correction and regression test; exclude unrelated customer-management changes.
