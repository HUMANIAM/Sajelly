# Temporary proposals in a bounded store

**Status:** Accepted on 2026-11-30. Amended on 2026-12-01: Cancel names the request. Amended on 2026-12-02: the database guards integrity.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information), [DRAFT-002](../../../requirements/drafts.md#draft-002--review-proposed-details), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

[Durable progress](durable-drafts-and-evidence.md) remains the target. This decision covers interaction without persistence.

## Context

Without persistence, an interaction still needs a note under review, its revision, and a way to reject a correction made against an older revision. Confirm and abandoning an interaction send no request, so the backend never learns that a note is finished.

A cancelled request, though, keeps running on the backend. Unless the backend learns of the cancel, it can still save its result: a cancelled correction becomes the next revision, and the user's next correction against the revision on screen is refused as stale. [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information) requires that a result arriving after cancellation creates or updates nothing.

## Decision

- **In memory, bounded.** Proposals live in an in-memory SQLite database of at most 100 proposals. When a 101st arrives, the one changed longest ago leaves.
- **The database guards integrity.** SQLModel tables hold each proposal and its revisions, and their constraints refuse a negative amount, a revision below 1 or repeated for a proposal, a revision without its proposal, and an empty summary. The store offers only what the service needs.
  - There is no expiry.
  - A proposal that has left, or any proposal after a restart, is unknown (404).
- **Revisions guard corrections.** A correction names the revision it was made against. If that is no longer the current revision, nothing changes (409).
- **Cancel names the request.** Each request that can save, creating or correcting, carries an ID the client generates. Cancel sends that ID, and the store makes sure the request leaves no change:
  - **Still running:** its save is refused when its work ends.
  - **Already saved:** the change is undone while it is still the proposal's last change. A created proposal is removed; a correction's note and summary are restored.
  - The store keeps the cancel and the save atomic, because none of its methods awaits.
  - Speaking saves nothing, so it needs no ID; the client stops playback.

## Alternatives and consequences

- **Rejected, a file database now:** proposals would survive a restart, which is the later [durable progress](durable-drafts-and-evidence.md); the engine can point to a file then.
- **Rejected, plain objects in memory:** integrity would rest on the store's code alone.
- **Rejected, expiry by time:** it adds a clock and a second rule; the bound already limits memory.
- **Rejected, checking for a closed connection before storing:** a dropped network connection looks like a cancel, and it complicates every request.
- **Rejected, an event log with a reverting event:** reverting appends a revision, so the user's next correction against the revision on screen would still be stale.

**Consequences:**
- A restart loses every proposal under review.
- More than 100 simultaneous interactions would push out the oldest.
- The store remembers a bounded number of cancelled request IDs, so a cancel that arrives long before its request is forgotten.
