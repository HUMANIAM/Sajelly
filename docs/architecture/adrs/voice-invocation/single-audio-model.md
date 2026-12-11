# One Speech Model understands and speaks

**Status:** Accepted on 2026-11-30. Amendment proposed on 2026-12-11 to align with the approved Speech Model requirements.

**Requirements:** [SPEECH-MODEL-001 and SPEECH-MODEL-002](../../../requirements/speech_model.md), [VOICE-001](../../../requirements/voice_interaction.md#voice-001--describe-one-customer), [VOICE-003](../../../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [VOICE-007](../../../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

Refines [provider invocation outside business authority](provider-boundaries.md): one provider implements both speech understanding and generation behind a replaceable Speech Model boundary.

## Context

Speech entry must understand recordings of a customer's purchase in the language the user speaks (Egyptian Arabic in the first release), accept spoken corrections, and read a summary back to users who may not read the screen. An experimental pipeline of separate transcription, interpretation and speech models matched none of four recorded fixtures exactly: it lost names and amounts and reworded products.

`gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does not offer strict structured output. It accepts WAV or MP3, not WebM.

## Decision

- **One Speech Model boundary.** The current external provider is `gpt-audio-1.5`. One provider adapter implements speech understanding and generation; there is no separate transcription service. A scripted stub implements the same boundary without external calls.
- **Whole notes and replies.** A request carries decoded WAV and available current note and previous reply. Understanding returns a reply and, when there is new or changed information, the whole proposed note. A reply without a proposal leaves the current note unchanged. The external adapter hides the provider's function-calling protocol.
- **Validate structure, not business validity.** The adapter validates the structure of the provider response. Sajelly owns customer and financial rules and calculated amounts. A structurally usable note preserves stated amounts, even fractional, negative or conflicting values.
- **Malformed replies fail.** Invalid JSON, wrong types, an unknown function, or an unusable reply is a technical failure, not a successful clarification. No successful reply or proposal is returned; the current note stays unchanged. A stated amount that violates business rules is not a technical failure.
- **Caller owns context.** The model does not own interaction state. The caller supplies the current note and previous reply independently, including a previous question when there is no note. A changed proposal carries forward unrelated details (DRAFT-003); the application controls revisions.
- **The model writes the reply.** Each successful understanding request returns a short reply in the user's language. When Sajelly supplies validation findings, the model explains them without silently changing stated amounts; the full clarification workflow remains deferred.
- **Speech only on request.** In a separate request the model speaks supplied non-empty text with the configured supported voice, without additions, omissions or rephrasing. Empty text is invalid input; unusable audio is a technical failure.
- **The application owns the note and confirmation.** The reply helps the user review the understood information; speech generation faithfully speaks the supplied reply, not a new interpretation. Neither model output nor playback authorizes a business write.

## Alternatives and consequences

- **Rejected, a multi-model pipeline:** it needs three providers and failed the fixtures.
- **Rejected, one completion for the note and its audio:** not shown to work with function calling.
- **Rejected, a backend-written summary template:** it would guarantee the wording, but a model summary is enough to help the user check the note.

**Consequences:**
- DRAFT-003 rests on the model and the user's review. Only tests against the real provider can show it holds.
- The model's extraction accuracy and speech fidelity still require verification.
- The provider facts above come from its documentation; they are re-checked when the adapter is implemented.
