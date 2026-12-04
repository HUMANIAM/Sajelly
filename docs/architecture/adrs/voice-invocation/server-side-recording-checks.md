# The backend checks every recording before the model hears it

**Status:** Accepted on 2026-11-30. Amended on 2026-12-04: the size is the only limit, and Matroska is accepted with WebM, its format read by FFmpeg.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information).

## Context

Recordings must be WebM, or Matroska, which WebM is a subset of, and no larger than the supported size; how long they last is not limited. A recording exactly at the size limit is accepted. The audio model accepts WAV or MP3, not WebM.

## Decision

- **Before the model.** The backend checks size and format before invoking the audio model.
- **Size first.** The size is checked before anything is decoded, so an oversized upload is refused without being processed.
- **Decoded for the model.** It decodes the WebM or Matroska audio with PyAV and resamples it to the WAV the model needs. A recording that does not decode, or carries no audio, is unsupported.
- **FFmpeg reads the format.** FFmpeg's `matroska,webm` demuxer decides whether a recording is WebM or Matroska. The backend owns no container parser.
- **No tolerance.** A recording larger than the limit is refused; one exactly at it is accepted. The backend judges only what it receives. Keeping a recording within the limit is the client's concern.
- **Kept with its turn.** The voice interaction store keeps each recording on the turn it starts ([decision](../drafts/temporary-proposals.md)). A large upload may be spooled to a temporary file for the duration of the request.

## Alternatives and consequences

- **Rejected, limiting the length as well:** size alone bounds what the server receives and checks it before any decoding. A length limit would need the whole recording decoded before refusing it, and a client may record at any bitrate.
- **Rejected, refusing Matroska by reading the EBML DocType ourselves:** FFmpeg reads WebM and Matroska with one demuxer, so telling them apart would take a container parser of our own. The server decodes both the same way, so the distinction isn't worth owning a parser for a generic format.
- **Rejected, running a system `ffmpeg` in a subprocess:** it needs `ffmpeg` on every host and in CI, plus security-scanner exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.
- **Rejected, accepting WAV or MP3 from the client instead of WebM:** WAV would remove the conversion, but the same speech takes several times the bytes, so a recording reaches the size limit after a much shorter time, with a long, costly upload on a weak mobile connection. MP3 needs an encoder on the phone. Both would change VOICE-005.

**Consequences:**
- How long the model listens is bounded only through the size: a recording at a low bitrate can be long, and the model's time and cost grow with its length.
- Decoding every recording costs some CPU per request.
