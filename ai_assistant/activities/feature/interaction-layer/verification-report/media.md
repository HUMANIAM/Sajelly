# Verification report — recording rules (media)

The Tester's record of what the recording-rule tests verify, and what they
found. Each capability of the speech-entry backend has its own report in this
folder.

**Requirement:** [VOICE-005](../../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information), the recording rules: WebM only, and no larger than 2,000,000 bytes, however long the recording lasts.

**Tests:** [`test_media.py`](../../../../../backend/src/speech_entry/test/unit/test_media.py), unit level, against `validate_recording` and the failures it raises.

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
