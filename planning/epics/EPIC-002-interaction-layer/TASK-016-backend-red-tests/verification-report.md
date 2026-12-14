# Verification report — recording rules (audio decoder)

The Tester's record of what the recording-rule tests verify, and what they
found. Each capability of the speech-entry backend has its own report in this
folder.

**Requirements:** [VOICE-005](../../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) owns the recording acceptance policy; [AUDIO-001](../../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording) owns audio decoding. Today: decodable audio samples in Matroska, including WebM; 1 to 2,000,000 bytes; and up to 180 seconds of captured audio. The contract changed during review. Each section below verifies the contract of its own revision, and [Bounded decoding](#bounded-decoding) verifies the current one.

**Tests today:**
- [`test_service.py`](../../../../../backend/test/speech_entry/unit/test_service.py): VOICE-005's rules in `validate_recording`, at unit level.
- [`test_audio_decoder.py`](../../../../../backend/test/speech_entry/unit/test_audio_decoder.py): AUDIO-001, TC-AUDIO-001-001 to -017 (formerly TC-MEDIA-001 to -017).
- [`test_service_media.py`](../../../../../backend/test/speech_entry/integration/test_service_media.py): the service and the real decoder together.

Earlier sections name the files their revisions used:
- `test_media.py`, until the media and policy split, at [`c80c860`](https://github.com/HUMANIAM/WebAcademy/blob/c80c860/Sajelly/backend/test/speech_entry/unit/test_media.py);
- then `test_recording_policy.py` and `test_media.py`, at [`f415a44`](https://github.com/HUMANIAM/WebAcademy/tree/f415a44a1be87a1b119e6e54ebbf9877a60b514f/Sajelly/backend/test/speech_entry/unit).

| Acceptance criterion | Test case | Level | What it verifies | RED (`20ae098`) | GREEN (`68ed8c9`) |
| --- | --- | --- | --- | --- | --- |
| Valid recording accepted | TC-VOICE-005-01 | unit | a 5-second WebM recording is decoded to the WAV the model takes, of the same length | ❌ | ✅ |
| Exactly at the size limit | TC-VOICE-005-03 | unit | exactly 2,000,000 bytes is accepted; the Given checks the exact size first | ❌ | ✅ |
| Larger than 2,000,000 bytes | TC-VOICE-005-04 | unit | one byte over is refused, as 2.1 MB against a 2 MB limit | ❌ | ✅ |
| Larger than 2,000,000 bytes | TC-VOICE-005-10 | unit | the refusal's code, context and Egyptian Arabic explanation | ❌ | ✅ |
| Empty or corrupt recording | TC-VOICE-005-05, -06 | unit | an empty and a corrupt recording are unsupported | ❌ | ✅ |
| Unsupported format | TC-VOICE-005-07, -08 | unit | WAV and Ogg recordings are unsupported | ❌ | ✅ |
| Unsupported format; empty or corrupt | TC-VOICE-005-11 | unit | the unsupported recording's code and explanation | ❌ | ✅ |

At RED every one of these tests failed on `NotImplementedError` from `validate_recording` or `SajellyError`, the missing behavior; none failed on a test or its infrastructure. At GREEN they pass with their expectations unchanged.

**Not verified by this capability:**

- **Size limit reached, Pause and resume, Send while paused, Restart:** the client's behavior, verified on the frontend path.
- **Correction recording:** the same rules for a correction, verified where the service submits one.
- **Processing, Cancel, Late result after cancel, Rejected recording reported:** the service and the client, in the capabilities that follow.

## RED evidence

**Commit:** `20ae098`: the requirement, its links and the tests, on top of the production API (`9a582a6`), without behavior.

| Check | Result |
|---|---|
| Tests | Failed, as RED expects: the 9 recording-rule tests. The 5 health tests passed |
| Coverage | 99.40% (gate 90%) |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/47402901979)
- [Download test and coverage reports](https://github.com/HUMANIAM/WebAcademy/actions/runs/47402901979/artifacts/15877618618)

## GREEN evidence

**Commit:** `68ed8c9`: the minimal behavior, `validate_recording` in `media.py` and `SajellyError`'s `context` and `describe` in `errors.py`.

| Check | Result |
|---|---|
| Tests | Passed: 14 of 14, the 9 recording-rule tests and the 5 health tests |
| Coverage | 97.77% (gate 90%) |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/47403132727)
- [Download test and coverage reports](https://github.com/HUMANIAM/WebAcademy/actions/runs/47403132727/artifacts/15877507244)

## Verification after review

Review of #131 changed the contract and added regression tests. The RED and GREEN evidence above is kept as it was recorded.

| Change | Commit | What it verifies |
| --- | --- | --- |
| Matroska accepted; the format is FFmpeg's to read | `37df3e9` | TC-VOICE-005-33 and -34: Matroska audio, and Matroska with a WebM DocType in a Void, are decoded to the model's WAV. VOICE-005 now accepts WebM and Matroska. An interim EBML DocType parser (`9439788`, `e53afdb`) that refused Matroska was removed rather than owned |
| A WebM with an audio track but no samples is refused | `b7f208e`, `da2a842` | TC-VOICE-005-35. Validation already refused it: a guard for it never ran in CI, so it was removed and the test kept |
| Any length within the size limit | `58f8ce7` | TC-VOICE-005-36: a 241-second WebM, past the retired 240-second limit and within 2,000,000 bytes, is accepted and decoded to WAV of the same length |

**Commit:** `58f8ce7`

| Check | Result |
|---|---|
| Tests | Passed: 18 of 18, the 13 recording-rule tests and the 5 health tests |
| Coverage | 97.78% (gate 90%); `media.py` fully covered |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/47414878568)

## Test layout after review

The contributor chose a separate test tree and one execution against the
installed application (PR #142). The recording tests retain their IDs and
assertions; only their location and helper import change. The historical RED
and GREEN results above remain evidence for those revisions, not for the
new installed-package execution.

**Commit:** `569f715`, the media slice merged with `main` after #142

| Check | Result |
|---|---|
| Tests | Passed: 20 of 20 against the installed package, the 13 recording-rule tests, the 5 health tests and the 2 package tests |
| Coverage | 97.78% (gate 90%) |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/47494973229)

## Media and policy split

Review separated infrastructure from Sajelly's rules. `media.py` is a wrapper
around PyAV: `decode_to_wav` decodes a recording to the model's WAV and names
the container FFmpeg read. `service.py` holds VOICE-005's rules in
`validate_recording`: the size limit first, then decoding, then the accepted
containers. The recording-rule tests move to `test_recording_policy.py` with
their IDs and assertions unchanged. The test recordings are now generated by
FFmpeg's `aevalsrc` source instead of samples built by the tests.

| Test case | Level | What it verifies |
| --- | --- | --- |
| TC-MEDIA-001 | unit | a tone, a silent gap and the tone again keep their levels through decoding, within Opus's loss: the content survives, not only the format |
| TC-MEDIA-002, -003, -004 | unit | WebM, Ogg and WAV are decoded, each named by the demuxer FFmpeg used |
| TC-MEDIA-005, -006, -007 | unit | empty and corrupt bytes, and a WebM with video but no audio, are undecodable |
| TC-VOICE-005-37 | unit | the same video-only WebM is refused as unsupported: VOICE-005's undecodable recording |

**A correction to the record above.** The earlier "WebM without samples"
(TC-VOICE-005-35) was in fact 0 bytes. PyAV writes a container's header only
with its first packet, so a recording with no samples came out empty. The
decoded-frame guard removed in `da2a842` "because it never ran" never ran
because its input was empty. The helper now writes the header first, so the
recording really holds an audio track without samples. With that input, CI
showed a restored guard still never ran: FFmpeg refuses the recording before
decoding yields anything. That is evidence from the right input this time, so
`media.py` keeps no guard, and TC-VOICE-005-013 and TC-MEDIA-010 keep the
case covered. Splitting empty from undecodable is what exposed the mistake.

The CI run that verifies this revision is linked from the PR's verification
section.

## Acceptance criteria per property, tests in their language

Review reshaped VOICE-005 with equivalence partitioning and boundary value
analysis. A recording has three properties: its format, its size and its
audio. Each one gets a pair of criteria, one accepted and one rejected, and
only that property varies while the others stay valid. Each input sits with
the property it violates: an empty recording violates the size, so Sajelly now
rejects it as `empty_recording` (422) before decoding, with its own
explanation.

The tests tell the same story:
- **The helper:** `a_recording(format, size, audio)` describes a recording the way VOICE-005 does. Its defaults are a valid recording, so each test names only what it varies.
- **The tests:** `test_format`, `test_size` and `test_audio` follow the acceptance rows, and `test_explains_a_rejection` covers what each rejection says.
- **Media's checks:** the WAV format and length checks belong to `test_media.py`, whose contract is decoding over time.
- **Media knows nothing of its callers.** `decode_to_wav(recording, wav_format)` decodes to whatever WAV format its caller requests, and its contract names no PyAV or FFmpeg terms: a `WavFormat` is channels and a sample rate, and the container is media's own `Container`. Replacing the library would change `media.py` alone. The model's format (`MODEL_WAV`), `AudioInput` and `SpokenAudio` belong to the audio model's contract, and `VoiceRecording` belongs to the voice interaction model.
- **Removed:** the length row, since size is the contract however long a recording plays, and the Matroska decoy, which guarded a parser that no longer exists.

The test IDs run in three digits, in the order of the acceptance rows. The
tables above keep the IDs their runs used; this is how they map:

| Before | Now | What changed |
| --- | --- | --- |
| TC-VOICE-005-01, -33 | TC-VOICE-005-001, -002 | WebM and Matroska are accepted; the WAV format and length are TC-MEDIA-002 |
| TC-VOICE-005-07, -08 | TC-VOICE-005-003, -004 | WAV and Ogg are rejected as unsupported |
| TC-VOICE-005-11 | TC-VOICE-005-005 | the unsupported recording's explanation |
| TC-VOICE-005-03 | TC-VOICE-005-006 | exactly 2,000,000 bytes is accepted |
| TC-VOICE-005-05 | TC-VOICE-005-007 | 0 bytes is now rejected as `empty_recording`, not as unsupported |
| TC-VOICE-005-04 | TC-VOICE-005-008 | 2,000,001 bytes, now a real WebM, is rejected as 2.1 of 2.0 MB |
| — | TC-VOICE-005-009 | new: the empty recording's explanation |
| TC-VOICE-005-10 | TC-VOICE-005-010 | the size limit's explanation |
| — | TC-VOICE-005-011 | new: a WebM with sound is accepted |
| TC-VOICE-005-06 | TC-VOICE-005-012 | a WebM cut off before its audio; bytes in no known format are TC-MEDIA-007 |
| TC-VOICE-005-35, -37 | TC-VOICE-005-013, -014 | an audio track without samples, and no audio track |
| TC-VOICE-005-34, -36 | — | removed: the Matroska decoy, and the length row |
| TC-MEDIA-001 | TC-MEDIA-001 | the sound survives decoding |
| — | TC-MEDIA-002, -003 | new: the WAV format the caller requests, as long as the input |
| TC-MEDIA-002 to -007 | TC-MEDIA-004 to -009 | the container read, and what cannot be decoded |
| — | TC-MEDIA-010 | new: an audio track without samples cannot be decoded |

The CI run that verifies this revision is linked from the PR's verification
section.

## Bounded decoding

Review found that a small upload could decode to unbounded audio in memory. The
contributor limited captured audio to 180 seconds and separated the policy from
the mechanism:
- **The service** owns the rule: `MAX_RECORDING_SECONDS` and `RecordingTooLong`, with the limit in minutes.
- **The audio decoder** enforces a limit its caller supplies: `decode_to(recording, target, max_seconds)` raises `DecodedDurationExceeded`.

The RED was designed and reviewed in its own PR,
[#147](https://github.com/HUMANIAM/WebAcademy/pull/147), and merged into this
branch. It renamed `media.py` to `audio_decoder.py` and renumbered the tests; its
[testing handover](../../../review/separation-of-policy-and-mechanism/testing.md)
records the new IDs. The sections above keep the IDs their runs used.

| Acceptance criterion | Test case | Level | What it verifies | RED (`993e599`) | GREEN (`af5d7cb`) |
| --- | --- | --- | --- | --- | --- |
| Valid duration accepted | TC-VOICE-005-001, -014 | unit | the service asks the decoder for the model's format within `MAX_RECORDING_SECONDS`, which is 180 | ✅ | ✅ |
| Valid duration accepted | TC-VOICE-005-003 | integration | a real 180-second WebM is accepted, as exactly 4,320,000 samples at 24 kHz | ✅ | ✅ |
| Invalid duration rejected | TC-VOICE-005-015 | unit | `DecodedDurationExceeded` becomes `RecordingTooLong`, with the limit in minutes | ❌ | ✅ |
| Invalid duration rejected | TC-VOICE-005-016 | unit | the duration limit's Egyptian Arabic explanation | ✅ | ✅ |
| Invalid duration rejected | TC-VOICE-005-017 | integration | a real 180.1-second WebM is rejected with the three-minute limit | ❌ | ✅ |
| Decoder: duration boundary | TC-MEDIA-011, -012 | unit | one sample under the limit, and exactly at it, decode in full | ✅ | ✅ |
| Decoder: duration boundary | TC-MEDIA-013 | unit | one sample over the limit raises `DecodedDurationExceeded` | ❌ | ✅ |
| Decoder: duration boundary | TC-MEDIA-014 | unit | a real 30-second recording is rejected at a one-second limit | ❌ | ✅ |
| Decoder: bounded consumption | TC-MEDIA-015 | unit | with half-second frames and a one-second limit, decoding stops at the third frame and requests no fourth | ❌ | ✅ |

At RED, each ❌ failed only because the behavior was missing: `DecodedDurationExceeded` was not raised, or the service didn't map it. The ✅ cases already held. At GREEN, all pass with their expectations unchanged.

### RED evidence

**Commit:** `993e599`, #147's final RED, merged into this branch as `3839290`.

| Check | Result |
|---|---|
| Tests | 35 passed, 5 failed as RED expects: TC-MEDIA-013, -014, -015 and TC-VOICE-005-015, -017 |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/48577167758)

### GREEN evidence

**Commit:** `af5d7cb`, after main was merged in (`6f5fab1`).
- `_decode_frames` converts the first audio stream to the requested format frame by frame, with PyAV's `AudioResampler`, and flushes the resampler at the end.
- `decode_to` counts the samples and raises `DecodedDurationExceeded` before writing the frame that would pass the limit. The WAV is written frame by frame with the standard library's `wave`.
- The service maps the error to `RecordingTooLong`.

| Check | Result |
|---|---|
| Tests | Passed: 40 of 40 |
| Coverage | 98.25% (gate 90%) |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/48583066102)

### Verification after GREEN review

| Change | Commit | What it verifies |
| --- | --- | --- |
| The PyAV frame decoder is internal | `fae73d8` | `_decode_frames` keeps PyAV's types out of the public contract. TC-MEDIA-015 patches the private name, with its expectations unchanged |
| Audio that decodes to no samples is undecodable | `56853f2` (RED), `2a02228` (GREEN) | TC-MEDIA-016: an empty frame source raises `UndecodableRecording`, not a WAV header alone. At RED it failed with "DID NOT RAISE UndecodableRecording", and the other 40 tests passed ([CI run 48586446246](https://github.com/HUMANIAM/WebAcademy/actions/runs/48586446246)). At GREEN, 41 of 41 passed ([CI run 48586694159](https://github.com/HUMANIAM/WebAcademy/actions/runs/48586694159)) |
| A limit of a whole number of samples keeps its last sample | `82dc880` (RED), `132d116` (GREEN) | TC-MEDIA-017: 27 samples at 24 kHz within a limit of 27 / 24000 seconds are all kept. Floating point multiplies that limit back to 26.999999999999996 samples, so the decoder now adds a millionth of a sample before flooring. At RED only TC-MEDIA-017 failed, raising `DecodedDurationExceeded`; the other 41 tests passed ([CI run 48588963544](https://github.com/HUMANIAM/WebAcademy/actions/runs/48588963544)) |

**Commit:** `132d116`

| Check | Result |
|---|---|
| Tests | Passed: 42 of 42 |
| Coverage | 98.28% (gate 90%) |
| Lint / Format | Passed |
| Static analysis | Passed |
| Security checks | Passed |

- [View CI workflow run](https://github.com/HUMANIAM/WebAcademy/actions/runs/48589198688)

**Not verified:**
- **FFmpeg's own memory use:** the tests prove the decoder stops consuming frames at the limit, but they don't measure native memory.
- **The real WebM with an empty audio track** (TC-MEDIA-010): FFmpeg refuses it before any frame is decoded. So the no-samples check is reached through the controlled frame source in TC-MEDIA-016, not through that recording.

## Requirements traceability refactor

After #131 merged, the decoder's existing behavior received its own requirement [AUDIO-001](../../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording). VOICE-005 remains the service and user-facing recording acceptance policy. Decoder unit tests now carry `requirement("AUDIO-001")` and `TC-AUDIO-001-001` through `TC-AUDIO-001-017`; their previous IDs were `TC-MEDIA-001` through `TC-MEDIA-017`, with the same three-digit suffix for each case. Test inputs, expectations and production behavior are unchanged. Service and integration tests keep their VOICE-005 IDs. The historical results above retain their original revision-specific IDs; this mapping does not claim a new test run.

Three decoder behaviors still lack a dedicated test at this revision:

- Selecting the first audio stream when a recording contains two or more.
- Classifying a decodable source container as `OTHER`.
- Rejecting a recording that exceeds the duration limit only when the resampler emits its final samples.
