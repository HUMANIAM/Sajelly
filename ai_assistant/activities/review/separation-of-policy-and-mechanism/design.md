# Low-level design — bounded recording decoding

**Role:** Designer (Senenmut)  
**Status:** Design documented; awaiting review of the committed revision.

## Inputs

- [Approved review intent](intent.md)
- [Finding 1 in Claude's review](https://github.com/HUMANIAM/WebAcademy/pull/131#pullrequestreview-6245207732)
- [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)
- [Architectural decision](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)

## Contribution

The [backend design](../../../../backend/docs/design/README.md#bounded-recording-decoding) and its [class](../../../../backend/docs/design/diagrams/speech-entry-classes.puml) and [sequence](../../../../backend/docs/design/diagrams/speech-entry-sequence.puml) diagrams define the bounded media capability, its fixed application-owned output budget and the duration rejection path. The budget is calculated once, not for each recording. No new decoder class, dependency or unrelated redesign is introduced.

## Handover

The joint Designer + Tester RED commit supplies the callable production contracts and executable duration tests linked to VOICE-005, plus public media budget contract tests. Existing decoder behavior is deliberately preserved until GREEN. Verify the budget at and beyond the boundary, normalized output including flush, and the service's failure mapping without model or store invocation. The authoritative design owns the contracts; this handover records their location and remaining work.

The budget measures normalized samples, not timestamps or total process RAM. Timestamp discontinuities and precedence when multiple constraints are violated may warrant further review. This design retains the existing container check after decoding, now bounded; early rejection of unsupported containers and Claude's other findings are not claimed resolved.

The RED changeset adds tests, not the new decoding behavior. Expected failures are the over-duration policy and over-budget media assertions. The exact RED run is pending CI; it must show tests execute and fail for missing behavior rather than setup or compilation errors. UML rendering remains unverified.
