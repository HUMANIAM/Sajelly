# Changesets and commit intentions

This guide owns reusable delivery planning and commit activity vocabulary.
For inspecting, staging, recording commits, message formatting, and the commit
record structure, use the [Git commit workflow](../../docs/contribution/git_commit_guide.md).

## Changeset intentions

Start from the [Engineering Activity](../roles/engineering_activity.md) and the
available activity description, task, or issue. Agree on the intended changes;
all contributors follow that plan. Update it when evidence changes the proposed
split, and preserve the initiating intent, scope, and approval boundaries.

Keep the delivery plan with the activity's working artifacts.
Reference the activity description, task, or issue as its source. An existing execution plan or commit record can serve this purpose;
a separate document is not required.

Record each intended PR slice with **name, vertical outcome, dependency (or
none), and reviewer focus**. Show the PR dependency graph for multiple slices,
distinguishing planned slices from published PRs. For each slice, record:

- Commit intentions, components, full proposed messages, and intended files or hunks.
- Verification to perform, production behavior covered by tests, and known gaps.
- Exclusions and blocked work, with their reasons.
- Executed results and actual commit/PR links as they become available.

A plan is not execution evidence. Keep pending and executed work distinct.
Use [Notebook Import's record](../features/notebook-import/pr_commits.md) as a
historical example, and the [PR requirements](pr_description_guide.md#reviewable-changesets)
for reviewer-facing delivery.

## Commit activity intentions

When an activity produces a repository change, its commit activity describes
**why the committed change exists**, not merely which files it changes. Use one
of these values as the `activity` in the Git commit header defined by
[commit message definition](../../docs/contribution/git_commit_guide.md#commit-message-definition).

| Activity | Intention |
| --- | --- |
| **`host_fix`** | Correct a problem in hosting, deployment, infrastructure, a runtime environment, or environment-specific configuration without changing the intended product behavior. |
| **`bug_fix`** | Correct observable software behavior that does not meet its accepted requirement or intended outcome. |
| **`feature`** | Add or intentionally change a user-facing or system capability. |
| **`doc`** | Add, correct, or clarify documentation or durable project knowledge without changing executable behavior. |
| **`refactor`** | Improve internal structure or maintainability without intentionally changing observable behavior. |
| **`chore`** | Perform repository or engineering maintenance that does not fit another intention, such as dependency, tooling, or housekeeping work. |
| **`test`** | Add or improve tests, fixtures, test tooling, or verification evidence without intentionally changing production behavior. |

Choose the intention that describes the coherent committed outcome. A change
that contains independent intentions should be split into separate commits.
Exploration, analysis, and design may exist before a commit; when their results
enter the repository, classify the committed outcome rather than the
conversation that produced it.
