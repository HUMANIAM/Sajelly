# Writing a Sajelly PR description

Write a short review guide that helps an engineer understand the change, choose
where to start, and judge the verification. A sentence or a few bullets per
section is usually enough. Sajelly owns this format; generate the description
from the contract below.

Use the section names below as Markdown headings, including their emojis.

## Description contract

| Section | What to include |
| --- | --- |
| **🎯 Why** | Explain the need and how this change addresses it. Link an existing activity description or issue when relevant. Setup work can explain the collaboration need directly; do not invent an activity record retrospectively. |
| **📝 Changes** | Summarize the overall change in plain language. Leave individual file explanations in file comments. |
| **👀 How to review** | Give a starting point, a short reading order, and what to check. For dependent PRs, include a compact linked dependency graph and the direct parent. |
| **✅ Verification** | Summarize what was checked, the result, CI status, and any meaningful gap. Use ✅ for passed checks, ❌ for failures, ⏳ for pending checks, and ⏭️ for checks not run, with a reason. Link detailed evidence or include commands only when they help the review. |
| **👥 Review status** | State who has reviewed the change, the outcome, and any open findings. If review has not happened, say it is awaiting engineering review. |

Keep a single `Depends On: #<PR refs>` line, or `Depends On: none`. For a linear
stack, target the direct parent's branch so Files changed contains only this
PR's changes. Show published PR numbers in the review graph; label uncreated
slices as planned. A simple linked chain is enough for a short linear stack.
Use a larger diagram only when the dependencies need one. Link an existing
native stack map when available.

Explain a significant tradeoff in Why or How to review when it affects the
reviewer's decision. Separate design-rationale and testing-strategy sections
are not required. Do not fill the description with routine command logs,
check counts, repeated disclaimers, or implementation history.

## Prepare the review

[Inspect the branch against its base](git_guide.md#inspect-a-branch-against-its-base)
before describing it. Follow Sajelly's [reviewability requirements](../../ai_assistant/guides/pr_description_guide.md#reviewable-changesets).
Report checks against the revision actually examined. Keep failed checks and
open findings visible. A CI run that was not scheduled is not a passing run.

## File comments

Add one short GitHub comment to each changed file: one or two plain sentences
describing what changed. Add context only when it helps the reader understand
the diff. For a mechanical adjustment, name it directly.

For example: “Move the active review entry point into Notebook Import's workspace
and update its relative links.”

## Review and publication

At least one engineer other than the author reviews the change. People and agents
follow the same rule. Record the outcome honestly; an author explanation is not
an independent approval. Involve the responsible owner when requirements or
design change, then request review of the affected changes.

Respect the engineer's current publication instructions. Local review does not
authorize pushing, publishing comments, changing PR metadata, or merging.
