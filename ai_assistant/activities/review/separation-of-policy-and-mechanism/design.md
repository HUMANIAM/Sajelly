# Low-level design — Bounded recording decoding

## Contribution

Defined a format-selectable decoding capability with a duration constraint. The service owns recording policy and the domain error; the audio decoder owns the physical output bound.

## Engineering artifacts

- [Backend design](../../../../backend/docs/design/README.md#bounded-recording-decoding)
- [Class diagram](../../../../backend/docs/design/diagrams/speech-entry-classes.puml)
- [Sequence diagram](../../../../backend/docs/design/diagrams/speech-entry-sequence.puml)

## Handover

The intended interfaces and error context change in RED. Existing callable contracts remain intact until that contribution. Verification must distinguish bounded accumulation from rejection after decoding.

## PR

[PR #147](https://github.com/HUMANIAM/WebAcademy/pull/147)
