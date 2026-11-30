# Temporary proposals in a bounded store

**Status:** Accepted on 2026-11-30.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information), [DRAFT-002](../../../requirements/drafts.md#draft-002--review-proposed-details), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

[Durable progress](durable-drafts-and-evidence.md) remains the target. This decision covers interaction without persistence.

## Context

Without persistence, an interaction still needs a note under review, its revision, and a way to reject a correction made against an older revision. Confirm, Cancel and abandoning an interaction send no request, so the backend never learns that a note is finished. There is no cancel operation; the backend sees only a closed request.

## Decision

- **In memory, bounded.** Proposals live in an in-memory store of at most 100. When a 101st arrives, the one changed longest ago leaves.
  - There is no expiry.
  - A proposal that has left, or any proposal after a restart, is unknown (404).
- **Revisions guard corrections.** A correction names the revision it was made against. If that is no longer the current revision, nothing changes (409).
- **Cancel is the client's.** The client discards the whole note on Cancel. A result the backend finishes after a cancel reaches no one, and the bounded store eventually removes it. Nothing is saved either way.

## Alternatives and consequences

- **Rejected, expiry by time:** it adds a clock and a second rule; the bound already limits memory.
- **Rejected, checking for a closed connection before storing:** it complicates every request, and the client already discards the note.

**Consequences:**
- A restart loses every proposal under review.
- More than 100 simultaneous interactions would push out the oldest.
