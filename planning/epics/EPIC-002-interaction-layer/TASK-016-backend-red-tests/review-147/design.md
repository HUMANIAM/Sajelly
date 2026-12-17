# Low-level design — Bounded recording decoding

## Contribution

Defined a format-selectable decoding capability with a duration constraint. The service owns recording policy and the domain error; the audio decoder owns the physical output bound.

## Engineering artifacts

- [Backend design](../../../../../backend/docs/design/README.md#bounded-recording-decoding)
- [Class diagram](../../../../../backend/docs/design/diagrams/speech-entry-classes.puml)
- [Sequence diagram](../../../../../backend/docs/design/diagrams/speech-entry-sequence.puml)

## Handover

The frame-decoding contract is declared in RED; implementation and duration enforcement belong to GREEN. Verify the exact frame-consumption boundary and review the vendor integration for incremental output. The broader voice-interaction design includes four module paths without corresponding files on this branch; their links were removed without changing the design or introducing unrelated stubs. Reconcile those contracts in their owning realization activity.

## PR

[PR #147](https://github.com/HUMANIAM/Sajelly/commit/a6e9dd0ac1db116e94c3ce1e54c7b8c9b32777a4)
