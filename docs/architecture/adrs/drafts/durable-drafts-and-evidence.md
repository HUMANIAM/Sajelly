# Durable progress and immutable source evidence

**Status:** Proposed for engineer review.

**Requirements:** [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft), [DRAFT-004](../../../requirements/drafts.md#draft-004--handle-incomplete-or-invalid-drafts), [DRAFT-006](../../../requirements/drafts.md#draft-006--resume-unfinished-work), [DRAFT-007](../../../requirements/drafts.md#draft-007--preserve-record-history), [VOICE-006](../../../requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures), and [ACCESS-003](../../../requirements/access.md#access-003--traceability).

## Context

A recording can be uploaded successfully before interpretation fails. Corrections and unclear amounts must survive restarts without becoming confirmed financial truth. All helpers must find the same latest unfinished draft and understand the evidence behind later replacements.

## Decision

Persist draft state, unresolved issues, processing identities and status, correction context, recording manifests, and attributable events in the relational database. Store audio as immutable original or correction objects on the persistent recording volume. Do not use browser memory or provider conversation state as the recovery source.

Ingestion has a durable identity before processing begins. A recoverable-upload acknowledgement requires both durable bytes and a discoverable database reference. Interrupted ingestion retains a recoverable pending state; the receiving design must reconcile the media/database boundary rather than treating temporary or unreferenced files as an acknowledged upload.

Each accepted correction advances the draft revision and links its source and actor. Keep user-provided values distinct from calculated values and validation issues. Interpretation of an inconsistent remaining amount must not erase what the user supplied.

Confirmation links retained source evidence to the resulting records and removes the draft only from unfinished listings. A replacement preserves earlier recordings and correction events. A finalized draft remains historical; subsequent replacement is represented by another reviewed draft.

Retain required recordings and correction history indefinitely for the MVP, with protected retrieval after restarts. Backups and restore must preserve database references and recording bytes together. Raw access keys never become history; provider diagnostics are not automatically promoted into business evidence.

## Alternatives and consequences

Saving only the final extracted fields loses recovery after processing failure and the source of corrections. Treating each recording or correction as a new entry creates duplicate unfinished work. Storing one evolving draft plus linked immutable evidence preserves both current state and history.

The separate recording store requires ingestion and restore coordination, and indefinite retention increases capacity needs. Those operational responsibilities do not justify silent expiration or missing audio references.

## Review focus

Stop after upload, during interpretation, after a typed or spoken correction, and during confirmation. Resume through another authorized helper and verify the latest draft, known values, issues, recordings, and attribution. Confirm that earlier evidence survives replacement.

[Architecture](../../README.md#capture-and-interpret)
