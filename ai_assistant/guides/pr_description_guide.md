# Writing a Sajelly PR description

## Description contract

Use the [PR Description Template](../roles/template_pr_description.md) to guide the reviewer through your contribution.

- Introduce the contributor, date, agent, role and assistant once. Link the approved intent; if no intent artifact exists, disclose that rather than inventing one.
- Link the engineering artifacts at the reviewed revision. Explain what changed, guide the reader in review order, and disclose material assumptions. Keep one `Depends On:` line; link actual dependencies and target the direct parent's branch for stacked work.
- Report actual checks and individual CI jobs for the reviewed revision: ✅ passed, ❌ failed, ⏳ pending, ⏭️ not run or skipped (with reason). Keep failures visible in the collapsed summary; expand only to show concise evidence and a direct job-log link. Link the verification report when it exists. Omit unused placeholders.
- Record review cycles and their resolutions or open findings; state what the PR is waiting for.

## Prepare the review

Follow the [branch naming and activity categories](../roles/engineering_activity.md#activity-categories): `{ACTIVITY}/{current_format}`. [Inspect the branch against its base](git_tool_guide.md#inspect-a-branch-against-its-base) and follow [reviewability requirements](../roles/reviewer.md#reviewable-changesets). A missing or skipped CI run is not a pass.

### Publication check

Before publishing and after reading the PR back from GitHub, check the template's heading order, attribution, single dependency line, evidence and links. Resolve conflicts with the contributor before publishing.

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
