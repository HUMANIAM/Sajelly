# Sajelly PR reviewability requirements

This guide owns Sajelly's requirements for reviewable changesets. The
[PR description guide](../../docs/contribution/pr_description_guide.md#description-contract)
owns the human-facing description format and file-comment guidance.

## Reviewable changesets

- Deliver small, focused PRs with few changed files and a clear contribution to the activity's outcome.
- Follow the activity's agreed changeset intentions and scope.
- Applicable CI must pass before delivery is reported complete. State when no workflow covers the changes instead of claiming CI passed; report pending, failed, and skipped checks accurately.
- Every production change has at least one relevant test demonstrating its behavior. Documentation and tooling changes use checks appropriate to their outcome.
- Write clear commit messages using Sajelly's [commit guide](git_commit_guide.md).
- Use the exact section headings and emojis from the [description contract](../../docs/contribution/pr_description_guide.md#description-contract).
- Show dependencies and review order, identify each direct parent, and distinguish planned slices from published PRs.
- Give each changed file a [short description](../../docs/contribution/pr_description_guide.md#file-comments) of its change.

The engineer starts with the description and diff, then follows the review path
and verification evidence. Internal findings remain tied to the examined
revision and must be resolved or explained. Separate phase reports are not
mandatory reviewer reading.
