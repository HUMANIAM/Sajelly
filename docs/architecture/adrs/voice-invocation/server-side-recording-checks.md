# The backend checks every recording before the model hears it

**Status:** Accepted on 2026-11-30; amended on 2026-12-04 and 2026-12-08. Clarification proposed on 2026-12-11.

**Context:** Encoded size alone cannot bound decoded audio. A small compressed recording can expand substantially.

## Decision

The [Interaction Service](../../interaction_service.md) owns recording acceptance. The [Audio Decoder](../../audio_decoder.md) derives and incrementally enforces the decoded output bound using the caller's duration limit and requested format.

Use PyAV with bundled FFmpeg libraries. Let FFmpeg classify WebM and Matroska instead of implementing a container parser.

## Rationale and consequences

Rejecting only after full decoding risks excessive accumulated output. Calculating PCM size in the service would couple policy to the audio representation. Using a standalone FFmpeg subprocess adds host dependencies and process management.

The bound applies to decoded output per recording, not all process memory. Accepted recordings and cancellation follow the interaction requirements; storage behavior is a separate decision.

[Requirements: AUDIO-001](../../../requirements/audio_decoder.md) · [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information)
