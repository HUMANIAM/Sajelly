# Engineering Activity

## Shared engineering contract

**Mandatory for every role and engineering activity.** The repository must enable the contributor, reviewers and future maintainers to understand the software and the human reasoning that shaped it without access to earlier AI conversations.

- **Intent:** The first engineering artifact is `intent.md`, the contract between the contributor and [Zorba, the Intent Engineer](zorba.md). Zorba owns its creation and maintenance using the [intent clarification procedure](intent_clarification.md); the contributor approves its content. Specialists consume the approved contract and realize it through their own engineering responsibilities. They do not create a competing intent or change the agreed scope. Reuse the approved intent for continuing work; ordinary questions and exploration need no activity.
- **Contribution:** Each activity produces a meaningful change to a project artifact or engineering-process artifact, or records a justified decision not to proceed. Each role maintains the affected authoritative knowledge it owns. Do not change unaffected sources merely to satisfy a checklist.
- **Communication:** The `ai_assistant/` workspace is a persistent communication channel among AI engineers, reviewers and future maintainers. Preserve useful context, discoveries, rationale (including significant rejected alternatives), scope, assumptions, open questions, evidence and guidance for the next engineer. Use the smallest useful artifact or update an existing one; do not copy transcripts or duplicate authoritative definitions.
- **Authority:** Project documentation, code, tests and configuration own the knowledge appropriate to their purpose; role, guide and workflow artifacts own engineering-process policy. Activity artifacts link those sources and explain the contribution. A proposed decision must not be presented as accepted or implemented. Significant accepted decisions belong in their authoritative location.
- **Loose coupling:** Every role must follow the [Documentation Guide](../guides/documentation.md) when creating, updating or reviewing engineering artifacts. Preserve artifact ownership and keep collaboration context separate from system knowledge.
- **Completion:** The author and reviewer use the same agreed task acceptance criteria, Definition of Done and applicable engineering knowledge. Where a task exists, reference its [task contract](../../product-backlog/task_template.md); otherwise make the acceptance and completion conditions explicit in the existing activity artifacts without creating a duplicate task. Apply the [same assessment standard](reviewer.md#3-assessment) in self-review and independent review. Before handover or reporting completion, identify the approved intent, affected authoritative artifacts (or explain why none needs change), meaningful communication/evidence, unresolved blockers and next owner when applicable. The receiving engineer and reviewer must be able to proceed using the repository alone. Zorba checks these obligations without substituting its judgment for specialist or human approval.

The [Intent Guide](../guides/intent.md) governs communication and intent capture. This contract takes precedence over older Sajelly role/workflow wording that conflicts with intent ownership, mandatory intent or authoritative knowledge maintenance.

## Responsibility

An Engineering Activity connects an approved [intent](template_intent.md) to its realization, verification and review. The [activity contract](#activity-contract) guides engineering planning and communication after intent approval; it is not a second intent template.
It supports feature implementation, bug fixes, quality setup, documentation,
refactoring, operations, reviews, and other engineering work.

Any engineering specialist can describe and carry forward an activity.
Tasks, commits, and PRs realize its outcome; one activity can require several
focused changesets. An activity category does not force every commit to use the
same intention: feature implementation can produce doc, feature, and test commits,
and a review can lead to changes owned by several engineering roles. Classify each
commit by its own outcome, as defined in the [activity categories](#activity-categories).

A contributor may initiate a review as a client of Zorba while also participating as an
engineer. Zorba clarifies that contributor's intent and coordinates the review; the
author and reviewer retain their respective responsibilities under the [review guide](../guides/review_wow.md).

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
| **`review`** | Examine an existing contribution to understand and assess its promises, changes and evidence; clarify findings and agree their disposition. A review may produce feedback, agreed corrections, or a justified decision that no change is needed. |

## Activity contract

Use this contract to guide engineering work and handovers. Reuse the approved intent by reference; keep planning details in the appropriate activity communication or delivery plan, not in intent.md. Required information may already exist in linked artifacts; do not force separate files or repeated sections. Keep unknown facts explicit. The example illustrates the information, not a mandatory document format.

| Field | What it tells the reader | Required | Generation guidance |
| --- | --- | --- | --- |
| **Intent** | Who is asking for what, and why it matters. | Yes | Preserve the initiating request and its reason. Describe the need without inventing a solution. |
| **Category** | The kind of engineering activity. | Yes | Select exactly one value from the finite set of [activity categories](#activity-categories). Classify the requested activity; individual commits use the intention matching their own outcome. |
| **Expected outcome** | What should be different when the activity is finished. | Yes | State the observable result of the requested activity. |
| **Scope** | What this activity includes and excludes. | When boundaries need clarification | Name the included work and relevant exclusions. Preserve unresolved boundaries as open questions. |
| **Completion conditions** | The task acceptance criteria and Definition of Done. | Yes | Establish the observable outcome the contribution must achieve and the applicable quality, evidence and review conditions for completion. Link an existing task rather than duplicate its contract. Keep planned checks distinct from executed results. |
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
