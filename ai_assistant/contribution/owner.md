# 👤 Owner

Own the contribution from its first local change to its integration. The reviewer is its first client.

## 🛠️ Prepare

Start from the agreed intent and the [engineering workflow](../workflow/README.md). Work on a focused branch. Use [Git](git.md) to record meaningful outcomes, verify the actual changeset and self-review against the [assessment standard](../roles/reviewer.md). Preserve unrelated work.

## 📤 Publish

Use [GitHub](github.md) to publish a draft PR. Follow the [pull request template](pull_request_template.md).

- Title: headline of the main commit.
- Branch: `<activity>/<component>/<short-name>`.
- Labels: the kinds of change; milestone: the epic when applicable; assignee: yourself, the owner.
- Pin artifact links to the published head (base revision for removed files). Link the intent and role handover, including assumptions and open questions. Report actual self-review and CI results.

### 🧭 Review guidance

Use the [PR template](pull_request_template.md#-review-guidance) to make a map of the contribution. Give each capability its purpose and ordered file links; let the reviewer choose their route. This replaces introductory file comments.

## 🙋 Invite review

Read the published description as the reviewer would. Check it against the template and actual changeset, open the [review tracker](README.md#-review-tracker), mark the PR ready and invite the reviewer when authorized.

## 💬 Answer and refine

Check each finding before acting. Answer with evidence: what changed, why no change is needed, or why it belongs to another contribution. When correcting a reviewed commit, use [fixup commits](git.md#-address-review-findings). Push corrections, answer the findings and ask for the next review. The reviewer checks the corrections and resolves the threads they accept. Update the tracker as findings are resolved.

Refresh the PR description, pinned links and CI snapshot after each push and before final review. The linked CI checks are the source of truth.

When we disagree, the owner decides the disposition with a clear recommendation, one question at a time. A disagreement does not turn a blocking finding into independent approval.

## 🔀 Integrate

Only after independent approval and applicable verification, [fold the fixes](git.md#-fold-review-fixes), confirm equivalent approved content and [merge](github.md#-integrate) with a merge commit. If the base, approved head or content changes, return to review as needed. Never publish or merge on behalf of the owner without authorization.
