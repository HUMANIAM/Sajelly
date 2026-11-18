# Git commits — engineering history

A commit is a note to the next engineer. Explain **what changed and why** so they can follow the history from Git and the task reference.

Keep one record per task under `## Commits` in the feature’s `ai_assistant/features/<feature-name>/pr_commits.md`. Append your record and preserve earlier entries. Fill in **Executed** after each step. A short entry is enough for a straightforward commit.

Start from the activity’s agreed [changeset intentions](#changeset-intentions). All contributing engineers follow that plan and the shared [PR reviewability requirements](pr_description_guide.md#reviewable-changesets).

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

## 1. Inspect and verify

[Inspect local changes](git_tool_guide.md#inspect-local-changes). Identify the task ID and name from the branch. Flag a missing task reference before committing.

Decide which changes belong to the task. Look for accidental deletions, secrets, generated files, and unrelated work. Run the checks that fit the change and exercise any changed user-facing behavior. Record what you inspected, what ran, the results, and any gaps.

## 2. Plan the commits

Group changes by activity and component. Give independently useful changes their own commit. Put dependencies first and keep each commit verifiable on its own.

Record the ordered groups, exact files or hunks, and complete messages. Mark which groups are ready. For exclusions, give the file or diff reference and the reason. Set aside any group that depends on a blocked change.

## 3. Commit and confirm

When authorized to commit, [stage and check](git_tool_guide.md#stage-and-check-changes) the next ready group. [Inspect local changes](git_tool_guide.md#inspect-local-changes) again. Confirm the staged diff matches the plan and the verification still applies. If unrelated staged work blocks an isolated commit, report it and leave it in place.

[Record and confirm the commit](git_tool_guide.md#record-and-confirm-a-commit) using the planned message. Record the hash against its plan entry and note what remains uncommitted. Report the commits, checks, and exclusions. Work through the other ready groups in order.

## Commit record

```markdown
### <task-id-task-name>

1. **Inspect and verify**
   - **Executed** — <changes inspected, checks, results, and gaps>
2. **Plan the commits**
   - **Executed** — <ordered groups, exact files or hunks, ready or blocked>
   - **Message** — <full message for each commit>
   - **Excluded** — <file or diff reference and reason, if any>
3. **Commit and confirm**
   - **Executed** — <hash for each recorded commit and what remains>
```

## Commit message definition

```text
<activity>(<component>): <short outcome phrased as an action>

<Optional body explaining what changed and why>

Task: <task-id-task-name>
```

- **Activity** follows the shared [commit activity intentions](#commit-activity-intentions).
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
of these values as the `activity` in the Git commit header defined by
[commit message definition](#commit-message-definition).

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
