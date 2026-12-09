# Low-level design — Bounded recording decoding

## Contribution

Defined the bounded media capability, its application-supplied output budget and the duration rejection path. Established the callable contracts for RED without implementing the new enforcement.

## Engineering artifacts

- [Backend design](../../../../backend/docs/design/README.md#bounded-recording-decoding)
- [Class diagram](../../../../backend/docs/design/diagrams/speech-entry-classes.puml)
- [Sequence diagram](../../../../backend/docs/design/diagrams/speech-entry-sequence.puml)
- [Media contract](../../../../backend/src/speech_entry/media.py)

## Handover to Tester and Implementer

Verify the duration and output boundaries, including output during flush, and demonstrate bounded accumulation rather than rejection only after decoding. The interface and resource-enforcement questions in the PR must be resolved before GREEN.

## PR

[PR #147](https://github.com/HUMANIAM/WebAcademy/pull/147)
