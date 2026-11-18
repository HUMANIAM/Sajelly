# Sajelly engineering guides

These guides describe how human engineers and agents work together on Sajelly.
They cover clarifying work, delivering focused changes, verifying results, and
preparing changes for engineering review. The same approach supports features,
bug fixes, refactoring, quality setup, infrastructure, and documentation.

## How we work

- **Clarify the activity.** Establish the need, scope, expected outcome, and completion conditions using the [Engineering Activity contract](../roles/engineering_activity.md).
- **Agree on the next step.** Identify the responsible engineer and the decisions or prerequisites needed to begin. Choose the depth of analysis and design that fits the activity.
- **Deliver small changes.** Keep each PR focused on a clear outcome, with understandable commits and visible dependencies when several PRs are needed.
- **Verify and review.** Check the result against the agreed outcome, make evidence and gaps clear, and resolve review findings. Publish and merge within the human engineer's authorization.

Keep reusable guidance here, with one authoritative guide per subject. Activity
artifacts, decisions, progress, and delivery evidence belong in the relevant
activity workspace. [Sajelly's engineering workflow](../../AGENTS.md) defines the
project boundaries and points to these guides.

![Feature-based development with the V-model: connect requirements and design to unit, component, integration, and system verification](wow.png)

## Find the guide for your work

| Work | Guide |
| --- | --- |
| Explain a change clearly | [Writing guide](writing_guide.md) |
| Run checks and review GitHub gate results | [Sajelly quality gates](quality_gates.md) |
| Inspect branches, diffs, and staged scope | [Git commands](git_tool_guide.md) |
| Plan, record, and verify commits | [Commit guide](git_commit_guide.md) |
| Explain the goal, solution, review focus, and evidence | [PR description guide](pr_description_guide.md) |
| Review a changeset and resolve findings | [General review rules](pr_description_guide.md#general-review-rules) |
| Structure and review low-level design | [Low-level design and review](design_review_guide.md) |

Use the written commit guide's activity names and `Task:` footer. The image's
commit and PR examples illustrate traceability; they do not introduce a second
naming convention. Follow [Sajelly's engineering workflow](../../AGENTS.md)
and its locally owned commit and review guides.

## Plan verification alongside the work

Use the V-model mapping when an activity involves requirements or design.

| Define and decompose | Corresponding verification evidence |
| --- | --- |
| Product intent and system requirements | System acceptance against the user outcome |
| Subsystem responsibilities and contracts | Integration checks between the real subsystems |
| Component behavior | Component checks for that responsibility and its failures |
| Classes, interfaces, and detailed design | Focused unit checks for the implemented behavior |

Plan the matching evidence when defining each level; record results only after
executing it. Each implementation slice carries its own relevant checks. Final
system acceptance closes the cross-feature path and does not replace earlier
verification. Evidence names the requirement, checked revision, environment,
steps or command, result, and any limitation.
