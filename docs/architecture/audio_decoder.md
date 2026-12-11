# 🎵 Audio Decoder

The Audio Decoder is a reusable backend component that converts encoded recordings into the audio format requested by its caller.

## 🧩 Component

| | Description |
| --- | --- |
| Input | Encoded recording, requested output format and maximum decoded duration. |
| Output | Decoded audio and source container. |
| Source containers | Matroska (including WebM), Ogg, WAV or other decodable containers. |
| Output format | 16-bit PCM WAV, mono or stereo, with the requested sample rate. |
| Dependency | PyAV (`av`), using its bundled FFmpeg libraries. |

## 🛡️ Bounded decoding

The decoder derives a maximum decoded output size from the supplied duration and output format. It decodes incrementally and stops before accumulating output beyond that bound, returning no partial audio.

The bound applies to accumulated decoded audio, not total process memory. The decoder distinguishes undecodable recordings from recordings that exceed the duration limit.

## 🔗 Integration

The [Interaction Service](interaction-layer.md) owns recording acceptance. Sajelly currently accepts WebM and Matroska recordings up to 2 MB and 180 seconds, and requests mono, 24 kHz, 16-bit PCM WAV for the Speech Model. At this configuration, the maximum decoded PCM payload is 8.64 MB (excluding the WAV header).

These limits are supplied by the caller, not hardcoded into the decoder.

## 📚 References

- [Requirements: AUDIO-001](../requirements/audio_decoder.md#audio-001--decode-a-recording) and [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information)
- [ADR: Server-side recording checks](adrs/voice-invocation/server-side-recording-checks.md)
- [Low-level design: Bounded recording decoding](../../backend/docs/design/README.md#bounded-recording-decoding)
