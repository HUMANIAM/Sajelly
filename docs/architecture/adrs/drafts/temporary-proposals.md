# Temporary interaction state

**Status:** Accepted on 2026-11-30; amended 2026-12-01, 2026-12-02 and 2026-12-03. Amendment proposed on 2026-12-11; storage design deferred.

**Context:** The first voice-interaction slice needs review and correction without saving confirmed financial records.

## Decision

Keep temporary interaction state separate from confirmed records. Context includes the current note and previous successful reply independently. A reply without a proposal retains the current note; a technical failure must not replace it.

In the first slice, cancellation abandons the request and discards its recording. Late results must not create or update a draft or record. The review acknowledgement saves nothing.

## Rationale and consequences

The accepted storage baseline remains: in-memory SQLite, at most 100 sessions, least-recently-updated eviction, no time expiry, unknown sessions after eviction or restart (404). Session and turn constraints enforce valid unique revisions, parent session and locale codes; at most one correction is active. Failed corrections release the session without replacing the draft.

VOICE-005 supersedes retaining cancelled recordings and disallowing cancellation of the first request. The remaining storage design and retention of failed recordings will be reviewed with the Voice Interaction Store.

Temporary state is not a solution for the later durable-recovery requirements.

[Voice interaction requirements](../../../requirements/voice_interaction.md) · [Durable progress proposal](durable-drafts-and-evidence.md)
