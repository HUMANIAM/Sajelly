# TASK-017 — Backend audio decoder GREEN tests

[Intent](../intent.md) · [Verification](../TASK-016-backend-red-tests/verification-report.md)

## Metadata

| Field | Value |
| --- | --- |
| **ID** | `TASK-017` |
| **Type** | `feature` |
| **Status** | `done` |
| **Epic** | [EPIC-002 — Interaction Layer](../README.md) |
| **Feature** | Audio decoder and recording validation |
| **Dependencies** | TASK-016 |
| **Owner** | Implementer and Tester |

## Purpose

Realize the audio decoder and recording-validation contracts so the approved RED tests pass for the right reasons.

## Scope

- Incremental decoding and duration enforcement, nonempty decoded audio, and translation of decoder failures into Sajelly recording errors.
- Verify the implemented capability against [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) and record evidence.

Other backend capabilities and frontend behavior are outside this task.

## Acceptance criteria and Definition of Done

- [x] Approved RED expectations pass; the decoder enforces the supplied duration and the service owns the recording policy.
- [x] Review regressions pass without weakening expectations.
- [x] Applicable quality gates pass, evidence is recorded, and the implementation review is complete.

## Delivery

- [PR #131](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5).
- CI at fe4ce27: 42 tests passed, 98.28% coverage; all five jobs passed.
- Final GREEN review.
- [Verification report](../TASK-016-backend-red-tests/verification-report.md).

Task completion accepted by the Contributor; [#131 merged](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5). Current decoder traceability: [AUDIO-001](../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording); VOICE-005 remains the recording acceptance policy. Native decoder memory is not measured. Mid-stream format-change error handling remains a follow-up before HTTP exposure.
