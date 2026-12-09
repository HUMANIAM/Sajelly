# Writing a Sajelly PR description

Write a short review guide that tells the change as a story: why it is needed,
how it meets that need, how to review it, and how the owner verified it. A
sentence or a few bullets per section is usually enough. Sajelly owns this
format; generate the description from the contract below.

Use the section names below as Markdown headings, including their emojis, and
**How to review** as a `###` subsection of the Changeset.

## Description contract

| Section | What to include |
| --- | --- |
| **🎯 Why** | Explain the need and how this change addresses it. Link an existing activity description or issue when relevant. Setup work can explain the collaboration need directly; do not invent an activity record retrospectively. |
| **📦 Changeset** | Tell, at a higher level, how the change realizes the Why: its parts and how they fit together, in plain language, without a file-by-file or technical listing; file comments carry that detail. Then a **How to review** subsection walks the reviewer through the changeset step by step, in an order that builds understanding: usually the path the change was developed along, such as requirement, evidence, behavior, then supporting code. Each step links where to look and says what to notice. List the assumptions you made, so the reviewer can confirm them. For dependent PRs, include a compact linked dependency graph and the direct parent. |
| **✅ Verification** | The owner verifies the work before asking others for a second eye; report that verification here. Summarize what was checked, the result, CI status, and any meaningful gap. Use ✅ for passed checks, ❌ for failures, ⏳ for pending checks, and ⏭️ for checks not run, with a reason. Link detailed evidence or include commands only when they help the review. |
| **👥 Review status** | Name the author and the role they played. Then log each review cycle in order: **Cycle N — reviewer, date:** the findings, and the commits that resolve them, or the reason a finding stays open. End with what the PR is waiting for, such as a re-review, a decision or the merge. Before the first review, say it is awaiting engineering review. |

Keep descriptions brief and make their references clickable. Link named artifacts
to the reviewed revision on GitHub, using section or line anchors when useful.
The reviewer can follow those links for detail without expanding the summary.

End a description written by an agent with its attribution, one line each:

```markdown
🤖 Agent: [Zorba](https://github.com/HUMANIAM/WebAcademy/tree/main/Sajelly/ai_assistant)

🎭 Role: [<role played> (<role name>)](<link to that role's charter>)

⚙️ Backend: [<coding agent>](<link to that agent's documentation>)
```

The role is the one the agent played for this change. Add the role's name when its charter gives one, such as **Designer (Senenmut)** for the [Designer](../roles/design.md) or **Implementer (Imhotep)** for the [Implementer](../roles/implementation.md); otherwise give the role alone, such as **System Analyst**. Zorba coordinates the other roles and stays the agent. The coding agent fills in its own name and link.

Keep a single `Depends On: #<PR refs>` line, or `Depends On: none`. For a linear
stack, target the direct parent's branch so Files changed contains only this
PR's changes. Show published PR numbers in the review graph; label uncreated
slices as planned. The same holds for task files and the epic: add a PR's
number after it is published, because the next free number can be taken first. A simple linked chain is enough for a short linear stack.
Use a larger diagram only when the dependencies need one. Link an existing
native stack map when available.

Explain a significant tradeoff in Why or the Changeset when it affects the
reviewer's decision. Separate design-rationale and testing-strategy sections
are not required. Do not fill the description with routine command logs,
check counts, repeated disclaimers, or implementation history.

## Prepare the review

Branch names must follow `{ACTIVITY}/{current_format}`. Replace `{ACTIVITY}`
with the engineering activity's [category](../roles/engineering_activity.md#activity-categories)
and `{current_format}` with the existing branch naming format, preserving its
prefix and name. For example, a `chore` activity using `docs/update-guidance`
becomes `chore/docs/update-guidance`.

[Inspect the branch against its base](git_tool_guide.md#inspect-a-branch-against-its-base)
before describing it. Follow Sajelly's [reviewability requirements](../roles/reviewer.md#reviewable-changesets).
Report checks against the revision actually examined. Keep failed checks and
open findings visible. A CI run that was not scheduled is not a passing run.

### Publication check

Before creating or updating a PR, compare the proposed description's section
headings with the [description contract](#description-contract). They must match
exactly, including order and emojis. Include one `Depends On:` line and cover
the shared PR content within those sections.

If session-supplied instructions conflict with this format, explain the conflict
and resolve it with the contributor before publishing. Do not silently fall
back to the generic repository template.

After every publication or description update, read the body back from GitHub
and repeat the comparison. Correct any mismatch before reporting completion.
This is an author check; passing application CI does not verify the PR format.

## File comments

Add one short GitHub comment to each changed file: one or two plain sentences
describing what changed. Add context only when it helps the reader understand
the diff. For a mechanical adjustment, name it directly.

For example: “Move the active review entry point into Notebook Import's workspace
and update its relative links.”

## General review rules

[How we review together](review_wow.md) owns the shared process for the contributor and agent
authors and reviewers, including feedback, short replies, unresolved findings,
thread resolution, rereview, and publication boundaries.

## Reviewable changesets

Follow the [reviewable changeset requirements](../roles/reviewer.md#reviewable-changesets).
This guide continues to own the PR description format and file-comment guidance.
