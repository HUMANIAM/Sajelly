# One audio model understands and speaks

**Status:** Accepted on 2026-11-30.

**Requirements:** [VOICE-001](../../../requirements/voice_interaction.md#voice-001--describe-one-customer), [VOICE-003](../../../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [VOICE-007](../../../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

Refines [provider invocation outside business authority](provider-boundaries.md): one provider implements both interpretation and speech.

## Context

Speech entry must understand recordings of a customer's purchase in the language the user speaks (Egyptian Arabic in the first release), accept spoken corrections, and read a summary back to users who may not read the screen. An experimental pipeline of separate transcription, interpretation and speech models matched none of four recorded fixtures exactly: it lost names and amounts and reworded products.

`gpt-audio-1.5` accepts audio input, produces audio output and supports function calling. It does not offer strict structured output. It accepts WAV or MP3, not WebM.

## Decision

- **One model.** A single audio model, `gpt-audio-1.5`, both understands recordings and speaks summaries. There is no separate transcription or speech service.
- **Whole notes through a function call.** For a new recording or a correction, the model returns the **whole** note as currently understood through `update_note`. Its reply can ask for clarification alongside the note. When it cannot identify any note or update to propose, it can return a question alone.
- **Validated arguments.** The application validates the function's arguments, because the model offers no strict structured output.
- **Malformed replies fail.** Invalid JSON, wrong types, an unknown function, an amount that is not a whole, non-negative number of pounds, or an empty summary is a provider failure. Nothing is stored and the request is not retried.
- **Each correction supplies the whole note.** A changed note becomes the next revision. The model carries forward unrelated details (DRAFT-003), and the user checks the result on review.
- **The model writes the summary.** Each note or question comes with a short summary written by the model in the note's language.
- **Speech only on request.** The summary is spoken, by the same model in a separate request, only when the user asks to hear it. No audio is produced that the user may not need.
- **The note stays the authority.** The spoken summary may not match the note word for word. It helps the user check the note.

## Alternatives and consequences

- **Rejected, a multi-model pipeline:** it needs three providers and failed the fixtures.
- **Rejected, one completion for the note and its audio:** not shown to work with function calling.
- **Rejected, a backend-written summary template:** it would guarantee the wording, but a model summary is enough to help the user check the note.

**Consequences:**
- DRAFT-003 rests on the model and the user's review. Only tests against the real provider can show it holds.
- The model's extraction accuracy has not been measured.
- The provider facts above come from its documentation; they are re-checked when the adapter is implemented.
