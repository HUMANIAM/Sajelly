# Durable progress and immutable source evidence

**Status:** Deferred proposal; review with storage architecture.

**Context:** Later releases must recover unfinished drafts across restarts and preserve the evidence behind confirmed changes.

## Decision proposed

Persist draft state, processing status, actor attribution, correction history and recording references in relational storage. Keep source recordings as immutable objects on persistent storage. A recoverable upload requires durable bytes and a discoverable reference.

Preserve stated values separately from calculated values, link evidence to confirmed records, and retain required history indefinitely for the MVP. Coordinate backup and recovery across both stores. Reconcile interrupted ingestion; unreferenced audio is not an acknowledged upload. Resume the latest draft, preserve earlier evidence on replacement, and retain finalized drafts as history. Cancellation in the first interaction slice follows VOICE-005, not this durable recovery proposal.

## Rationale and consequences

Saving only final fields loses recovery and evidence. Separate recording objects avoid storing audio blobs in the database, but ingestion and restore must maintain consistent references.

[Draft requirements](../../../requirements/drafts.md) · [Voice interaction requirements](../../../requirements/voice_interaction.md)
