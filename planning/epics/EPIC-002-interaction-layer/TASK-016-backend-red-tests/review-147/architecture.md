# Architecture — Bounded recording decoding

## Contribution

Separated the recording duration policy from its physical enforcement. Speech Workflow supplies the duration constraint and requested audio format; media infrastructure owns bounded decoding.

## Engineering artifacts

- [System architecture](../../../../../docs/architecture/README.md#4-components-and-responsibilities)
- [Interaction layer](../../../../../docs/architecture/interaction_service.md#-recording-policy)
- [Recording checks decision](../../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)

## Handover to Designer

Express the recording limit through the media contract in duration, while preserving the guarantee that accumulated decoded audio is bounded during decoding.

## PR

[PR #147](https://github.com/HUMANIAM/Sajelly/commit/a6e9dd0ac1db116e94c3ce1e54c7b8c9b32777a4)
