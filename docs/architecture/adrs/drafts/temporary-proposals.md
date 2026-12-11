# Temporary proposals in a bounded store

**Status:** Accepted on 2026-11-30. Amended on 2026-12-01: Cancel names what it cancels. Amended on 2026-12-02: the database guards integrity, and a draft is a voice interaction session whose every turn is a revision. Amended on 2026-12-03: a correction the model cannot answer frees the session.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information), [DRAFT-002](../../../requirements/drafts.md#draft-002--review-proposed-details), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

[Durable progress](durable-drafts-and-evidence.md) remains the target. This decision covers interaction without persistence.

## Context

Without persistence, an interaction still needs a note under review, its revision, and a way to reject a correction made against an older revision. Confirm and abandoning an interaction send no request, so the backend never learns that a note is finished.

A cancelled request, though, keeps running on the backend. Unless the backend learns of the cancel, it can still save its result: a cancelled correction becomes the next revision, and the user's next correction against the revision on screen is refused as stale. [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information) requires that a result arriving after cancellation creates or updates nothing.

## Decision

- **A draft is a voice interaction session.** The session holds its metadata and a list of turns. Each turn keeps the user's recording, its language and currency, and the Speech Model's successful reply with an optional whole proposed note. The current note is retained when no proposal is returned; the previous successful reply remains available as context even if no note exists. Every turn is the session's next revision; there is no special case for an answer that only asks a question.
- **In memory, bounded.** Sessions live in an in-memory SQLite database of at most 100 sessions. When a 101st starts, the one updated longest ago leaves.
  - There is no expiry.
  - A session that has left, or any session after a restart, is unknown (404).
- **The database guards integrity.** SQLModel tables hold each session and its turns, and their constraints refuse a revision below 1 or repeated for a session, a turn without its session, and a language or currency that is not a code. The store offers only what the service needs.
- **A correction applies to the draft.** It names no revision, so it cannot be stale. A session has exactly one draft and at most one ongoing correction; the database enforces both.
- **Cancel names the session.** Its ongoing correction becomes cancelled, and the draft stays as it was. Nothing is deleted:
  - When the model answers, the answer is kept on the cancelled turn, which never becomes the draft.
  - Without an ongoing correction, the cancel is refused (409); the first draft can never be cancelled.
  - The store keeps the cancel and the save atomic, because none of its methods awaits.
  - Speaking saves nothing, so it needs no ID; the client stops playback.
- **A failed correction frees the session.** When the model cannot answer, the ongoing correction becomes failed and keeps its recording. The draft stays as it was, and the session takes the next correction rather than refusing it as ongoing.

## Alternatives and consequences

- **Rejected, a file database now:** sessions would survive a restart, which is the later [durable progress](durable-drafts-and-evidence.md); the engine can point to a file then.
- **Rejected, plain objects in memory:** integrity would rest on the store's code alone.
- **Rejected, expiry by time:** it adds a clock and a second rule; the bound already limits memory.
- **Rejected, checking for a closed connection before storing:** a dropped network connection looks like a cancel, and it complicates every request.
- **Rejected, an event log with a reverting event:** reverting appends a revision, so the user's next correction against the revision on screen would still be stale.

**Consequences:**
- A restart loses every session under review.
- More than 100 simultaneous interactions would push out the oldest.
