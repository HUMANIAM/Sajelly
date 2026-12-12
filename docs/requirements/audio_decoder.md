# Audio Decoder Requirements

The audio decoder is a reusable backend capability. It converts recordings into the audio representation requested by its caller and reports decoding failures. [VOICE-005](voice_interaction.md#voice-005--record-customer-information) owns Sajelly's recording acceptance policy, including its allowed input containers and size and duration limits. The decoder does not choose those limits or user-facing messages.

### AUDIO-001 — Decode a Recording

**Product reference:** [Recording and speech interaction](voice_interaction.md#voice-005--record-customer-information) and the [product definition](../product_definition.md).

**Requirement**

Given encoded recording bytes, a requested decoded format and a finite, nonnegative maximum decoded duration in seconds whose product with the requested sample rate is finite, the audio decoder shall:

- Decode the first audio stream to the requested 16-bit PCM WAV representation, with the requested mono or stereo channel count and sample rate. Preserve the captured audio content and duration subject to the source encoding and target sample resolution.
- Return the decoded audio together with its source container classification: Matroska (including WebM), Ogg, WAV, or other.
- Reject empty or corrupt recordings, recordings without an audio stream, and recordings that produce no decoded samples as undecodable.
- Enforce the caller's duration limit inclusively on the normalized audio samples, including any final samples emitted when decoding finishes. A whole sample at the limit shall not be lost due to floating-point rounding; the established numerical tolerance is one millionth of a sample.
- Stop consuming normalized audio frames once the next frame would exceed the permitted sample count, without accumulating that frame into the output or returning partial audio. Report a duration-limit violation distinct from undecodable audio.

The bound applies to accumulated decoded output and frame consumption at the decoder's boundary, not total process or vendor-library memory. The caller decides which source containers, encoded sizes and duration limits are acceptable.

**Acceptance Criteria**

For successful decoding, the remaining input and target constraints hold.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Audio content preserved | **Given** a decodable recording containing sound and silence<br>**When** decoded<br>**Then** its sound and silence levels are preserved within encoding and conversion precision. | [TC-AUDIO-001-001](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Requested representation | **Given** decodable audio and a supported requested output format<br>**When** decoded within the duration limit<br>**Then** the returned audio has the requested channel count, sample rate and PCM sample width, preserving the captured duration at the target sample resolution. | [TC-AUDIO-001-002](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-003](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Source container identified | **Given** decodable audio in a known container<br>**When** decoded<br>**Then** the result identifies the source container, independently of the output format. | [TC-AUDIO-001-004](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-005](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-006](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Invalid recording rejected | **Given** empty or corrupt recording bytes, or a recording without an audio stream<br>**When** decoding is requested<br>**Then** decoding reports undecodable audio rather than success. | [TC-AUDIO-001-007](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-008](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-009](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| No decoded samples rejected | **Given** a recording that contains no decodable audio samples<br>**When** decoding is requested<br>**Then** decoding reports undecodable audio rather than returning an empty WAV. | [TC-AUDIO-001-010](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-016](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Below duration limit | **Given** decodable audio shorter than the supplied limit<br>**When** decoded<br>**Then** the complete normalized audio is returned. | [TC-AUDIO-001-011](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Exactly at duration limit | **Given** decodable audio exactly at the supplied limit<br>**When** decoded<br>**Then** every permitted normalized sample is returned, including when numerical rounding would otherwise lose the final sample. | [TC-AUDIO-001-012](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-017](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Above duration limit | **Given** decodable audio exceeding the supplied limit<br>**When** decoded<br>**Then** decoding reports a duration-limit violation and returns no partial audio. | [TC-AUDIO-001-013](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-014](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Consumption stops at limit | **Given** normalized audio frames whose next frame would exceed the supplied limit<br>**When** that frame is encountered<br>**Then** decoding stops without requesting subsequent frames or adding the exceeding frame to the output. | [TC-AUDIO-001-015](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit (duration exception and frame requests). [Decoder guard before the WAV write](../../backend/src/speech_entry/audio_decoder.py#L148-L159) · code inspection (exceeding frame excluded from output). |
