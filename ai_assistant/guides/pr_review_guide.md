# Reviewing a Sajelly pull request

Start with the PR description and diff. The description should explain why the
change exists, what changed, where to start reviewing, and what was verified.
Use Sajelly's [description contract](pr_description_guide.md#description-contract)
when preparing that handoff.

## Review the changes

1. [Inspect the branch against its base](git_tool_guide.md#inspect-a-branch-against-its-base). Confirm the changeset has one clear outcome and check the PR dependencies and review order.
2. Follow the suggested review path and read the surrounding code or documents. Challenge the decision inputs, state transitions, missing or stale information, and failure behavior where relevant.
3. Judge verification against the change: relevant tests for production behavior, document checks for document changes, and truthful CI results. Run checks needed to resolve uncertainty, and state any limits.
4. Record findings with a file or line, the concrete problem, and a suggested correction. Keep the overall review short. Review evidence must identify the examined revision.

Existing internal evidence can support the review. A separate report or one
report per phase is not required. Preserve historical reports as historical
evidence rather than making them prerequisites for reading a current PR.

## Close the review

Respond to every substantive finding with a correction or a clear reason for
not applying it. Link the relevant resolution, and review affected changes again
when requirements or design change. An author handoff is not an independent
approval.

Publish reviews and comments only when authorized. Respect a local-only review
request; it does not authorize pushing, publishing, approving, or merging.
