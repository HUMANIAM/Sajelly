# Contributing to Sajelly

Start with the user outcome, then follow it through requirements, design,
implementation, and verification. Keep each PR focused enough to review end to
end. One feature owner keeps the decisions and evidence connected while human
and agent contributors work on individual tasks.

![Feature-based development with the V-model: connect requirements and design to unit, component, integration, and system verification](wow.png)

## Find the guide for your work

| Work | Guide |
| --- | --- |
| Explain a change clearly | [Writing guide](writing_guide.md) |
| Inspect branches, diffs, and staged scope | [Git commands](git_guide.md) |
| Plan, record, and verify commits | [Commit guide](git_commit_guide.md) |
| Explain the goal, solution, review focus, and evidence | [PR description guide](pr_description_guide.md) |
| Review a revision and record actionable findings | [PR review guide](pr_review_guide.md) |

Use the written commit guide's activity names and `Task:` footer. The image's
commit and PR examples illustrate traceability; they do not introduce a second
naming convention. The [repository workflow contract](../../../AGENTS.md) and
its shared commit/review conventions still apply.

## Follow the feature through the V-model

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

## Apply the guides to the current feature

Notebook Import's plan is in [PR #11](https://github.com/HUMANIAM/WebAcademy/pull/11),
depending on Sajelly import [PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10).
The engineer has directed continuation; the focused [design stack](https://github.com/HUMANIAM/WebAcademy/stack/13) beginning with readiness PR #12
is indexed through the active review entry point below. No PR is merged by that direction.

- Start with its [epic](../../product-backlog/epics/EPIC-001-notebook-import/README.md)
  and [planning anchor](../../ai_assistant/features/notebook-import/definition.md).
- Follow the [dependent PR slices and V-model mapping](../../ai_assistant/features/notebook-import/execution-plan.md)
  and [requirement/verification traceability](../../product-backlog/epics/EPIC-001-notebook-import/traceability.md).
- Find task commit records in [ai_assistant/features/notebook-import/pr_commits.md](../../ai_assistant/features/notebook-import/pr_commits.md).
- Find the active review through [ai_assistant/features/notebook-import/active-review.md](../../ai_assistant/features/notebook-import/active-review.md);
  the entry point and detailed reports live together in the feature workspace.

Planning approval precedes low-level design; design approval and real prerequisite
delivery precede implementation. Each PR receives independent agent review
before human review. Human approval is required for merges. This contribution
entry point records how the existing guides apply; it does not approve a phase,
implement a feature, or change the product baseline.
