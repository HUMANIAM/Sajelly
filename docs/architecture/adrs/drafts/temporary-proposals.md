# Temporary interaction state

**Status:** Accepted on 2026-11-30; amended 2026-12-01, 2026-12-02 and 2026-12-03. Amendment proposed on 2026-12-11; storage design deferred.

**Context:** The first voice-interaction slice needs review and correction without saving confirmed financial records.

## Decision

Keep temporary interaction state separate from confirmed records. Context includes the current note and previous successful reply independently. A reply without a proposal retains the current note; a technical failure must not replace it.

In the first slice, cancellation abandons the request and discards its recording. Late results must not create or update a draft or record. The review acknowledgement saves nothing.

## Rationale and consequences

The earlier in-memory SQLite proposal specified 100 sessions, least-recently-updated eviction, turn revisions and retained cancelled recordings. Its cancellation behavior conflicts with the current requirements. The proposed amendment replaces that behavior; storage limits, schema, retention and lifecycle must be reconsidered with the Voice Interaction Store.

Temporary state is not a solution for the later durable-recovery requirements.

[Voice interaction requirements](../../../requirements/voice_interaction.md) · [Durable progress proposal](durable-drafts-and-evidence.md)
