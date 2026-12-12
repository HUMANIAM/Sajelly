# 🔍 Reviewer

Help the owner deliver a contribution they and the next engineer can trust.

## 🔎 Understand and assess

Start with the PR review guidance, assumptions and open questions. Resolve blocking questions first. Use the capability index to navigate in the order that helps your assessment. Read the intent, relevant contracts and actual changeset. Use the [Reviewer role](../roles/reviewer.md) for the engineering assessment; use [Git](git.md) locally or [GitHub](github.md) in the shared workspace. Assess the actual revision, not the author's claims alone.

## 💬 Give feedback

Use the [review communication contract](../roles/reviewer.md#4-communicate-the-review). Give one concise overall review and link findings to the affected artifact or thread. Label each finding and offer a suggestion.

| Label | Meaning | Blocks approval? |
|---|---|---|
| 🔴 **issue** | A broken promise; must fix | Yes |
| 🟡 **suggestion** | Better, but not required | No |
| 🔵 **question** | Something needs clarification | Until answered |
| ⚪ **nitpick** | Small polish | No |
| 🟢 **praise** | Something that works well | No |

Inspired by [Conventional Comments](https://conventionalcomments.org/).

> 🔴 **issue:** The fold operation can push without checking for leftover fixes.
>
> **Suggestion:** Check for fixup commits before pushing.

Record the cycle in the [review tracker](README.md#-review-tracker). Recheck corrections against the new revision. Resolve accepted findings yourself and continue the conversation for unresolved ones. Retract or refine a finding when evidence contradicts it.

## ✅ Approve

Approve only when blocking findings are resolved and the evidence supports the agreed outcome. Name the approved head and any remaining limitations. The owner integrates the work. Neither a resolved thread nor green CI is approval.

If you author a correction, another contributor must review it. Sign AI communication as described in the [contribution contract](README.md).
