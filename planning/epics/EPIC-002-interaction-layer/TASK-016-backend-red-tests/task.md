# TASK-016 — Backend audio decoder RED tests

[Intent](../intent.md) · [Verification](verification-report.md) · [Review of #131](review-147/intent.md)

## Metadata

| Field | Value |
| --- | --- |
| **ID** | `TASK-016` |
| **Type** | `test` |
| **Status** | `done` |
| **Epic** | [EPIC-002 — Interaction Layer](../README.md) |
| **Feature** | Audio decoder and recording validation |
| **Dependencies** | TASK-015 |
| **Owner** | Tester |

## Purpose

Define executable expectations for the audio decoder and Sajelly's recording validation under [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information).

## Scope

- Decoder, recording-policy and service/decoder integration tests; relevant test recordings and requirement links.
- Meaningful RED evidence for the agreed duration bound, failure translation and review regressions.

Other backend capabilities and frontend behavior are outside this task.

## Acceptance criteria and Definition of Done

- [x] Tests cover the agreed recording constraints and decoder contract, with requirement-linked cases traceable in both directions.
- [x] RED failures identify missing behavior rather than test setup or collection errors.
- [x] Review corrections and regression tests are recorded in the verification report.

## Delivery

- [PR #131](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5) and [RED refinement #147](https://github.com/HUMANIAM/Sajelly/commit/a6e9dd0ac1db116e94c3ce1e54c7b8c9b32777a4).
- RED CI at 993e599: 35 passed, five expected failures. Subsequent targeted RED runs: TC-MEDIA-016 and TC-MEDIA-017.
- [Verification report](verification-report.md).

Task completion accepted by the Contributor; [#131 merged](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5). Current decoder traceability: [AUDIO-001](../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording); VOICE-005 remains the recording acceptance policy.
