# Git commits — engineering history

A commit is a note to the next engineer. Explain **what changed and why** so they can follow the history from Git and the task reference.

Git persists commit hashes, messages, and committed changes. Do not maintain a separate Markdown commit-history record.

Follow the [commit workflow](#changeset-intentions) below.

## Changeset intentions

Inspect the current changes, including staged, unstaged, and untracked files.
Group related changes into coherent commits, put dependencies first, and keep
unrelated changes separate. Write each message using the
[commit contract](#commit-message-definition).

## 1. Inspect and verify

[Inspect local changes](git_tool_guide.md#inspect-local-changes). Identify the task ID and name from the branch. Flag a missing task reference before committing.

Decide which changes belong to the task. Look for accidental deletions, secrets, generated files, and unrelated work. Run the checks that fit the change and exercise any changed user-facing behavior. Record what you inspected, what ran, the results, and any gaps.

## 2. Plan the commits

Group changes by activity and component. Give independently useful changes their own commit. Put dependencies first and keep each commit verifiable on its own.

Record the ordered groups, exact files or hunks, and complete messages. Mark which groups are ready. For exclusions, give the file or diff reference and the reason. Set aside any group that depends on a blocked change.

## 3. Commit and confirm

When authorized to commit, [stage and check](git_tool_guide.md#stage-and-check-changes) the next ready group. [Inspect local changes](git_tool_guide.md#inspect-local-changes) again. Confirm the staged diff matches the plan and the verification still applies. If unrelated staged work blocks an isolated commit, report it and leave it in place.

[Record and confirm the commit](git_tool_guide.md#record-and-confirm-a-commit) using the planned message. Confirm the hash and message in Git and note what remains uncommitted. Report the commits, checks, and exclusions. Work through the other ready groups in order.

## Commit message definition

```text
<activity>(<component>): <short outcome phrased as an action>

<Optional body explaining what changed and why>

Task: <task-id-task-name>
```

- **Activity** uses the [Engineering Activity categories](../roles/engineering_activity.md#activity-categories), chosen for the committed outcome.
- **Component** names the owning component or document area in lowercase words separated by hyphens.
- **Subject** states the outcome as an action. Keep the whole first line to 72 characters or fewer and omit the trailing period.
- **Body** explains the reason or tradeoff when the subject needs more context.
- **Task** matches the task ID and name established from the branch.

Leave a blank line between the subject, the body if present, and the task footer.

```text
bug_fix(operations): prevent duplicate writes on retry

Reuse the operation ID so a retry can return the original result
when the first write succeeds but its response is lost.

Task: APP-142-prevent-duplicate-writes
```

## Commit activity intentions

When an activity produces a repository change, its commit activity describes
**why the committed change exists**, not merely which files it changes. Use one
of the [Engineering Activity categories](../roles/engineering_activity.md#activity-categories)
as the `activity` in the Git commit header defined by
[commit message definition](#commit-message-definition).

Choose the intention that describes the coherent committed outcome. A change
that contains independent intentions should be split into separate commits.
Use `review` for a committed review outcome, such as durable findings or their
agreed disposition, and for each correction made during a review. A review
commit names the original commit it addresses in an `Addresses:` trailer and
links the review comment in a `Finding:` trailer. See
[Review commits](review_wow.md#review-commits).

Group all artifacts of one coherent engineering role contribution in the same
commit: its authoritative project changes and its necessary Zorba handover or
engineering-workspace changes. Do not scatter one role's contribution across
commits by file type, or combine unrelated role contributions. Separate logical design, joint RED (Designer contracts and Tester tests with requirement links), GREEN implementation and verification as defined by the [realization workflow](../workflow/realization/README.md). A coherent collaborative contribution can include multiple roles; attribute each role and keep the artifacts together.
Exploration, analysis, and design may exist before a commit; when their results
enter the repository, classify the committed outcome rather than the
conversation that produced it.
