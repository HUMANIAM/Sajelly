# The backend checks every recording before the model hears it

**Status:** Accepted on 2026-11-30.

**Requirements:** [VOICE-005](../../../requirements/voice_interaction.md#voice-005--record-customer-information).

## Context

Recordings must be WebM, at most 25,000,000 bytes and at most 240 seconds of captured audio. A recording exactly at a limit is accepted. The audio model accepts WAV or MP3, not WebM. Browsers often write WebM without a reliable duration, and a client's timer can run late.

## Decision

- **Before the model.** The backend checks size, format and duration before invoking the audio model.
- **Duration from the decoded audio.** It decodes the WebM audio with PyAV and measures the duration from the decoded samples, before resampling to the WAV the model needs.
- **No tolerance.** More than 240 seconds is rejected; exactly 240 seconds is accepted. The backend judges only what it receives. Keeping a recording within the limit is the client's concern.
- **Nothing kept.** Recordings are not stored. A large upload may be spooled to a temporary file for the duration of the request.

## Alternatives and consequences

- **Rejected, running a system `ffmpeg` in a subprocess:** it needs `ffmpeg` on every host and in CI, plus security-scanner exemptions for the subprocess calls. PyAV installs as a wheel that bundles FFmpeg's libraries.
- **Rejected, trusting the container's stated duration or the client's timer:** neither is reliable.
- **Rejected, accepting WAV or MP3 from the client instead of WebM:** WAV would remove the conversion and give an exact duration from its header, but a 4-minute recording grows from about 1–2 MB to about 11.5 MB. That means a long, costly upload on a weak mobile connection for every recording and correction, plus capture code the browser's recorder provides for free with WebM. MP3 needs an encoder on the phone. Both would change VOICE-005.

**Consequences:**
- A client must stop slightly before the limit if its own timing can overshoot.
- Decoding every recording costs some CPU per request.
