# The backend checks every recording before the model hears it

**Status:** Accepted on 2026-11-30. Amended on 2026-12-04: the size was the only limit, and Matroska was accepted with WebM, its format read by FFmpeg. Amended on 2026-12-08: duration and bounded decoding are required in addition to the encoded size limit.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information) (recording acceptance policy); [AUDIO-001](../../../requirements/audio_decoder.md#audio-001--decode-a-recording) (decoder behavior).

## Context

Recordings must be WebM or Matroska (of which WebM is a subset) and comply with the encoded size and captured audio duration limits in VOICE-005. A recording exactly at either limit is accepted if it meets the other constraints. The Speech Model receives decoded WAV as specified in SPEECH-MODEL-001; the external provider does not accept WebM. Limiting the encoded recording size does not sufficiently bound its decoded size: a small compressed recording can produce a large amount of decoded audio.

## Decision

- **Before the model.** The backend checks size, format and decoded audio duration before invoking the Speech Model.
- **Size first.** The size is checked before anything is decoded, so an oversized upload is refused without being processed.
- **Decoded for the model.** It decodes the WebM or Matroska audio with PyAV and resamples it to the WAV the model needs. A recording that does not decode, or carries no audio, is unsupported.
- **Bounded decoding.** The backend enforces a decoded PCM output budget during decoding rather than decoding the entire recording before checking its size. The Speech Workflow supplies the maximum duration and required audio format. The audio decoder derives the output budget from those inputs and enforces it during decoding, reporting a violation before exceeding it. This bounds accumulated decoded PCM output per recording, not the total memory consumption of the backend process.
- **FFmpeg reads the format.** FFmpeg's `matroska,webm` demuxer decides whether a recording is WebM or Matroska. The backend owns no container parser.
- **No tolerance.** A recording exceeding either limit is refused; one exactly at a limit is accepted if it satisfies the other constraints. The backend judges only what it receives. Keeping a recording within the limits is the client's concern.
- **Kept with its turn.** The voice interaction store keeps each recording on the turn it starts ([decision](../drafts/temporary-proposals.md)). A large upload may be spooled to a temporary file for the duration of the request.

## Alternatives and consequences

- **Superseded, size-only validation (2026-12-04):** the earlier decision rejected a duration limit on the assumption that the whole recording needed to be decoded before refusal. A client may record at any bitrate, so the encoded size alone cannot bound decoded audio. The new decision uses bounded decoding to enforce the duration-derived output budget without accumulating the entire oversized result.
- **Rejected, calculating the PCM budget in the Speech Workflow:** the application would have to know the physical representation of the requested audio, including sample width. The audio decoder owns that knowledge; a change in encoding must not require the application to recalculate the policy's representation.
- **Rejected, refusing Matroska by reading the EBML DocType ourselves:** FFmpeg reads WebM and Matroska with one demuxer, so telling them apart would take a container parser of our own. The server decodes both the same way, so the distinction isn't worth owning a parser for a generic format.
- **Rejected, running a system `ffmpeg` in a subprocess:** it needs `ffmpeg` on every host and in CI, plus security-scanner exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.
- **Rejected, accepting WAV or MP3 from the client instead of WebM:** WAV would remove the conversion, but the same speech takes several times the bytes, so a recording reaches the size limit after a much shorter time, with a long, costly upload on a weak mobile connection. MP3 needs an encoder on the phone. Both would change VOICE-005.

**Consequences:**
- The duration limit bounds the amount of normalized audio passed to the model, even for a low-bitrate recording.
- Decoding must stop when the next output would exceed the PCM budget derived from the supplied duration and format. Decoder and resampler overhead, other request memory and concurrent requests are outside this per-recording guarantee.
- Decoding recordings costs CPU per request; incremental enforcement avoids decoding the entire over-budget output.
