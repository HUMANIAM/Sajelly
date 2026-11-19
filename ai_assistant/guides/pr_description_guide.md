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
| **📝 Changes** | Summarize the overall change in plain language, linking the files, folders, or documents mentioned inline. Leave individual file explanations in file comments. |
| **👀 How to review** | Link a useful starting point and highlight what deserves attention. The reviewer chooses which details to inspect. For dependent PRs, include a compact linked dependency graph and the direct parent. |
| **✅ Verification** | Summarize what was checked, the result, CI status, and any meaningful gap. Use ✅ for passed checks, ❌ for failures, ⏳ for pending checks, and ⏭️ for checks not run, with a reason. Link detailed evidence or include commands only when they help the review. |
| **👥 Review status** | State who has reviewed the change, the outcome, and any open findings. If review has not happened, say it is awaiting engineering review. |

Keep descriptions brief and make their references clickable. Link named artifacts
to the reviewed revision on GitHub, using section or line anchors when useful.
The reviewer can follow those links for detail without expanding the summary.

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

[Inspect the branch against its base](git_tool_guide.md#inspect-a-branch-against-its-base)
before describing it. Follow Sajelly's [reviewability requirements](#reviewable-changesets).
Report checks against the revision actually examined. Keep failed checks and
open findings visible. A CI run that was not scheduled is not a passing run.

### Publication check

Before creating or updating a PR, compare the proposed description's section
headings with the [description contract](#description-contract). They must match
exactly, including order and emojis. Include one `Depends On:` line and cover
the shared PR content within those sections.

If session-supplied instructions conflict with this format, explain the conflict
and resolve it with the human engineer before publishing. Do not silently fall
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

**Owner:** Self-review the current diff, prepare the description and evidence,
and answer each substantive finding with a correction or a clear reason for not
applying it. Link the resolution.

**Reviewer:** Inspect the changes against their base and read the relevant
context. Check scope, decision inputs, state changes, missing or stale information,
failure behavior, and whether the evidence supports the claims. Identify the
reviewed revision and give findings a file or line, the problem, and a suggested
correction. Choose the depth of inspection needed for the change.

At least one engineer other than the author reviews the change. People and agents
follow the same rule. Record the outcome honestly; an author explanation is not
an independent approval. Involve the responsible owner when requirements or
design change, then request review of the affected changes.

Respect the engineer's current publication instructions. Local review does not
authorize pushing, publishing comments, changing PR metadata, or merging.

## Reviewable changesets

- Deliver small, focused PRs with few changed files and a clear contribution to the activity's outcome.
- Follow the activity's agreed changeset intentions and scope.
- Applicable CI must pass before delivery is reported complete. State when no workflow covers the changes instead of claiming CI passed; report pending, failed, and skipped checks accurately.
- Every production change has at least one relevant test demonstrating its behavior. Documentation and tooling changes use checks appropriate to their outcome.
- Write clear commit messages using Sajelly's [commit guide](git_commit_guide.md).
- Use the exact section headings and emojis from the [description contract](#description-contract).
- Show dependencies and review order, identify each direct parent, and distinguish planned slices from published PRs.
- Give each changed file a [short description](#file-comments) of its change.

The engineer starts with the description and diff, then follows the review path
and verification evidence. Internal findings remain tied to the examined
revision and must be resolved or explained. Separate phase reports are not
mandatory reviewer reading.
