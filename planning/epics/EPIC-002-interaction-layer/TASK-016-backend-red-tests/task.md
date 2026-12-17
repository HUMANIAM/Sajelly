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

- [PR #131](https://github.com/HUMANIAM/WebAcademy/pull/131) and [RED refinement #147](https://github.com/HUMANIAM/WebAcademy/pull/147).
- [RED CI at 993e599](https://github.com/HUMANIAM/WebAcademy/actions/runs/48577167758): 35 passed, five expected failures. Subsequent targeted RED runs: [TC-MEDIA-016](https://github.com/HUMANIAM/WebAcademy/actions/runs/48586446246) and [TC-MEDIA-017](https://github.com/HUMANIAM/WebAcademy/actions/runs/48588963544).
- [Verification report](verification-report.md).

Task completion accepted by the Contributor; [#131 merged](https://github.com/HUMANIAM/WebAcademy/commit/4907222741cbffaa8f51e0d47efebbfc364cef53). Current decoder traceability: [AUDIO-001](../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording); VOICE-005 remains the recording acceptance policy.
