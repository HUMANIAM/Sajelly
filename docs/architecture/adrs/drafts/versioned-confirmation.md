# Versioned review and atomic confirmation

**Status:** Deferred proposal; review with financial storage and confirmation.

**Context:** A reviewed draft or saved replacement target can change concurrently, and a response can be lost after a successful write.

## Decision proposed

Bind review to the draft revision and relevant saved-record versions. Only an explicit authorized confirmation reaches the confirmation boundary. Check current authorization, reviewed versions, customer identity and financial rules within the transaction that commits customer and sale data, history, draft finalization and a confirmation receipt.

Use a stable command identity: an identical authorized retry returns the original receipt, while a changed command or stale review is rejected. Speech failure cannot undo or repeat a committed save.

## Rationale and consequences

Version checks outside the transaction leave a race. Provider interpretation and client flags cannot authorize writes. Transactional version checks and durable receipts prevent stale or duplicate changes, at the cost of revision and receipt management.

[Draft requirements](../../../requirements/drafts.md) · [Sale requirements](../../../requirements/sales.md)
