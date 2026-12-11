# 📝 Commits

Everything about commits, and nothing more. A commit is a note to the next
engineer: what changed and why. Git keeps that history; we keep no other record
of it. The [Git tools](git_tool_guide.md) give the commands.

| Part | What it says |
|---|---|
| [🎯 One outcome per commit](#-one-outcome-per-commit) | What goes into one commit |
| [💬 The message](#-the-message) | How to write the headline, the why and the task |
| [🩹 Fixes during a review](#-fixes-during-a-review) | How to record review fixes, until they fold away |

## 🎯 One outcome per commit

- One commit holds one whole outcome that a reviewer can follow: the change,
  its intent and the documents it touches. Don't split it by file type.
- Keep unrelated changes in their own commits. Put a commit that others build
  on first.
- Before you commit, look for secrets, accidental deletions, generated files
  and work that isn't yours. Leave them out.
- In the [realization workflow](../workflow/realization/README.md), design,
  RED tests, GREEN code and verification are separate commits.

## 💬 The message

```text
<activity>(<component>): <what changed, as an action>

<Why, when the headline needs it>

Task: <task ID>
```

- **activity:** one of the [activity categories](../roles/engineering_activity.md#activity-categories),
  such as `doc`, `feature` or `bug_fix`.
- **component:** the part of the project it changes, in lowercase words joined
  by hyphens.
- **headline:** 72 characters at most, no full stop.
- **Task:** the backlog task, such as `TASK-030`.

```text
doc(zorba): give each Git tool one job

The Git guide taught Git in general. It now lists only the
commands our way of working uses, one tool per step.

Task: TASK-030
```

## 🩹 Fixes during a review

Make a fix with [🩹 fix](git_tool_guide.md#-fix). Git writes its headline:
`fixup!` and the headline of the commit it fixes. You write the rest: each fix,
with the link to its review comment.

```text
fixup! doc(zorba): give each Git tool one job

- Say once that green CI is not approval
  Finding: <link to the review comment>
- Name the base for a stacked PR
  Finding: <link to the review comment>
```

Fixes exist only during the review. They show what is addressed and what is
still open. Once the contributor approves, [🧩 fold](git_tool_guide.md#-fold)
puts each fix back into its original commit, so main gets only the original
commits.
