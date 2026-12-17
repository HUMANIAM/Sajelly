# Audio Decoder Requirements

The audio decoder is a reusable backend capability. It converts recordings into the audio representation requested by its caller and reports decoding failures. [VOICE-005](voice_interaction.md#voice-005--record-customer-information) owns Sajelly's recording acceptance policy, including its allowed input containers and size and duration limits. The decoder does not choose those limits or user-facing messages.

### AUDIO-001 — Decode a Recording

**Product reference:** [Recording and speech interaction](voice_interaction.md#voice-005--record-customer-information) and the [product definition](../product_definition.md).

**Requirement**

The caller provides a recording, the requested audio format and a maximum decoded duration in seconds. The duration limit must be finite and nonnegative. Its product with the requested sample rate must also be finite.

The decoder converts the first audio stream to 16-bit PCM WAV at the requested sample rate, with one or two channels. It preserves the recording's sound and duration within the precision of the conversion. It returns the audio and the original container type: Matroska (including WebM), Ogg, WAV or other.

The decoder rejects an empty or corrupt recording, a recording without audio, or one that produces no decoded samples. It reports an undecodable recording.

The duration limit includes the last decoded sample. The decoder allows every whole sample within the limit, including final samples emitted when decoding finishes. The tolerance for numerical rounding is one millionth of a sample.

If the next decoded frame would exceed the limit, the decoder stops consuming frames and does not add that frame to its output. It reports a duration-limit violation rather than returning partial audio.

This bound applies to decoded output and frame consumption at the decoder boundary, not total process or vendor-library memory. The caller chooses which containers, sizes and durations to accept.

**Acceptance criteria**

For successful decoding, the remaining input and target constraints hold.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Audio content preserved | **Given** a decodable recording containing sound and silence<br>**When** the caller asks the decoder to decode it<br>**Then** the decoder preserves its sound and silence levels within encoding and conversion precision. | [TC-AUDIO-001-001](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Requested representation | **Given** decodable audio and a supported requested output format<br>**When** the caller asks the decoder to decode it within the duration limit<br>**Then** the decoder returns audio with the requested channel count, sample rate and PCM sample width, preserving the captured duration at the target sample resolution. | [TC-AUDIO-001-002](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-003](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Source container identified | **Given** decodable audio in a known container<br>**When** the caller asks the decoder to decode it<br>**Then** the decoder identifies the source container, independently of the output format. | [TC-AUDIO-001-004](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-005](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-006](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Invalid recording rejected | **Given** empty or corrupt recording bytes, or a recording without an audio stream<br>**When** the caller asks the decoder to decode it<br>**Then** the decoder reports undecodable audio rather than success. | [TC-AUDIO-001-007](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-008](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-009](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| No decoded samples rejected | **Given** a recording that contains no decodable audio samples<br>**When** the caller asks the decoder to decode it<br>**Then** decoding reports undecodable audio rather than returning an empty WAV. | [TC-AUDIO-001-010](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-016](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Below duration limit | **Given** decodable audio shorter than the supplied limit<br>**When** the caller asks the decoder to decode it<br>**Then** the decoder returns the complete decoded audio. | [TC-AUDIO-001-011](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Exactly at duration limit | **Given** decodable audio exactly at the supplied limit<br>**When** the caller asks the decoder to decode it<br>**Then** the decoder returns every permitted decoded sample, including when numerical rounding would otherwise lose the final sample. | [TC-AUDIO-001-012](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-017](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Above duration limit | **Given** decodable audio exceeding the supplied limit<br>**When** the caller asks the decoder to decode it<br>**Then** decoding reports a duration-limit violation and returns no partial audio. | [TC-AUDIO-001-013](../../backend/test/speech_entry/unit/test_audio_decoder.py), [TC-AUDIO-001-014](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit |
| Consumption stops at limit | **Given** normalized audio frames whose next frame would exceed the supplied limit<br>**When** the decoder encounters that frame<br>**Then** the decoder stops without requesting subsequent frames or adding the exceeding frame to the output. | [TC-AUDIO-001-015](../../backend/test/speech_entry/unit/test_audio_decoder.py) · unit (duration exception and frame requests). [Decoder guard before the WAV write](../../backend/src/speech_entry/audio_decoder.py#L148-L159) · code inspection (exceeding frame excluded from output). |
