# Versioned review and atomic confirmation

**Status:** Proposed for engineer review.

**Requirements:** [DRAFT-001](../../../requirements/drafts.md#draft-001--confirm-replacement-of-saved-records), [DRAFT-002](../../../requirements/drafts.md#draft-002--review-proposed-details), [DRAFT-005](../../../requirements/drafts.md#draft-005--confirm-reviewed-draft), [ACCESS-003](../../../requirements/access.md#access-003--traceability), and [SALE-001–SALE-003](../../../requirements/sales.md).

## Context

The reviewed draft may change in another tab or through delayed interpretation. A saved replacement target may also change through another draft. A confirmation response can be lost after a successful commit. Neither the displayed snapshot nor the model's interpretation establishes current authorization to mutate business records.

## Decision

Persist draft revisions and issue server-produced review bundles that bind the proposed operation and reviewed details to a draft revision and all relevant saved customer/sale target versions. The client associates visual and spoken review with that bundle.

Only the explicit green-button or Overwrite command reaches Confirmation Service. There is no confirmation tool available to the interpreter. Receiving a review bundle, finishing speech processing, or resolving all issues never invokes this command.

A confirmation has a stable command identity bound to its actor, draft, review bundle, operation, and replacement target. After authenticating, check for an already committed result before rejecting stale versions. An identical authorized retry returns the original receipt even if the draft is now finalized or the record has since changed. That receipt identifies the earlier committed versions; retrieving current details is a separate read. Different intent under the same command identity is a conflict.

For a new command, validate current authorization, the unfinished draft, all reviewed versions, customer identification, and financial rules. Protect these checks through the write in the same database transaction. Commit customer and sale changes, history and evidence references, draft finalization, and the receipt together. Concurrent commands cannot both finalize the same reviewed draft.

Database uniqueness races and changed saved target versions reject the transaction without partial business writes. A renewed review produces another bundle and explicit confirmation attempt; it does not reuse an old overwrite instruction.

## Alternatives and consequences

Checking versions before opening the transaction leaves a race between validation and mutation. A client-only confirmation flag or an LLM decision cannot bind a write to durable reviewed state. Serializing all speech processing under a long database lock would obstruct concurrent helpers and hold locks across external calls.

Optimistic revisions with transactional conditional writes keep provider work outside the commit boundary. They require durable receipts and conflict responses. The designer may choose row locking or conditional updates, but must preserve the entire authorization and reviewed-state decision through commit.

If the commit outcome is unknown, reconcile the original command's receipt rather than issuing another write. Failure to deliver synthesized speech after a successful commit changes feedback status, not the committed business result.

## Review focus

Challenge both stale sources separately: an unchanged replacement draft whose saved target changed, and a changed draft whose target did not. Also consider lost responses, different retry identities from two helpers, changed payload under a reused identity, cancellation, and transaction failure after a customer write but before its sale.

[Architecture](../../README.md#confirm-or-replace)
