# 🤝 How we work together

Every change has two people:

| | |
|---|---|
| 👤 **Owner** | Owns the change: makes it, answers for it and merges it. |
| 🔎 **Reviewer** | Reviews the change and helps the owner get it right. |

Either one may work with an AI assistant, and what the assistant does is their
work. An assistant signs everything it writes, so everyone can see who wrote
what: `Sign-off: <assistant> (Zorba, <role>)`. An assistant never reviews or
approves a change it made.

## 🔁 The loop

| Step | Who | Does |
|---|---|---|
| 1 | 👤 Owner | [🙋 Asks for review](#-1-asking-for-review) |
| 2 | 🔎 Reviewer | [🔎 Reviews](#-2-reviewing) |
| 3 | 👤 Owner | [💬 Answers, 🩹 fixes and asks again](#-3-answering) |
| ↻ | | Steps 2 and 3 repeat until the reviewer ✅ approves |
| 4 | 👤 Owner | [🧩 Folds the fixes and 🔀 merges](#-4-folding-and-merging) |

The [🔁 review tracker](#-review-tracker) shows where the loop stands. When we
disagree, [🔐 the owner decides](#-the-owner-decides).

## 🙋 1. Asking for review

- Commit as the [📝 commit guide](git_commit_guide.md) says.
- Open the PR as the [📄 PR description guide](pr_description_guide.md) says,
  with a [📎 file note](pr_description_guide.md#-file-notes) on each changed
  file.
- Start the [🔁 review tracker](#-review-tracker).

## 🔎 2. Reviewing

Give one overall review: clear, short and focused, as the
[Zorba Reviewer](../roles/reviewer.md#4-communicate-the-review) shows. Then add
the cycle to the [🔁 review tracker](#-review-tracker).

Label every finding, and give it a suggestion. The labels follow
[Conventional Comments](https://conventionalcomments.org/):

| Label | Means | Blocks approval? |
|---|---|---|
| 🔴 **issue** | A promise is broken: must fix | Yes |
| 🟡 **suggestion** | Better, but not required | No |
| 🔵 **question** | The reviewer needs to understand something | Until answered |
| ⚪ **nitpick** | Small polish | No |
| 🟢 **praise** | Something that works well | No |

> 🔴 **issue:** 🧩 fold pushes without checking for leftover fixes.
>
> **Suggestion:** check for `fixup!` commits before the push.

## 💬 3. Answering

- Answer every finding, and help the reviewer decide. Say what you changed, or
  why not, or that it's out of scope, with a reference.
- Check a finding before you act on it, because a finding can be wrong.
- Fix with [🩹 fix](git_tool_guide.md#-fix). Resolve the thread once the fix is
  pushed, and mark it ✅ in the tracker.
- Ask for the next review.

## 🧩 4. Folding and merging

- Only after the reviewer approves. Green CI isn't approval.
- [🧩 Fold](git_tool_guide.md#-fold) every fix into its original commit, then
  merge with a merge commit.

## 🔁 Review tracker

One PR comment tracks the review cycles. Each cycle lists its comments by ID:
⏳ open or ✅ resolved. Update it as threads resolve. The approval ends it and
names the approved head for 🧩 fold.

```markdown
## 🔁 Review tracker

**Cycle 1** · <reviewer> · <date>
1. ✅ [<comment ID>](<link>)
2. ⏳ [<comment ID>](<link>)

**Cycle 2** · <reviewer> · <date>
1. ⏳ [<comment ID>](<link>)

✅ **Approved** · <reviewer> · <date> · head `<hash>`
```

## 🔐 The owner decides

- The owner says when to push, post and merge. A request to review isn't
  permission to push.
- When owner and reviewer disagree, the owner decides: one question at a time,
  with a recommendation.
