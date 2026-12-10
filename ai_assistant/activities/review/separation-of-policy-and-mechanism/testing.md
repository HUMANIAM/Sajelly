# Joint RED — Bounded recording decoding

## Contribution

Designer: align the public audio decoder target, duration parameter, returned audio and domain error with the accepted design. Tester: align existing duration and explanation cases; verify TC-MEDIA-014 against the real PyAV-backed public capability and TC-MEDIA-015 against observed source-frame consumption.

The regression uses a 30-second compressed recording and a one-second duration limit (48,000 PCM bytes). Python-traced peak must not exceed the limit plus a provisional 256 KiB overhead allowance. The fixture is constructed before tracing. The test addresses output accumulation, not total process memory or native allocation. TC-MEDIA-015 separately observes source frames requested by the decoder and checks that rejection occurs before the complete recording is consumed; it does not measure native read-ahead. Native allocation measurement remains separate; the earlier subprocess experiment did not measure it.

## Handover

The old decode loop deliberately remains unbounded in RED. Duration enforcement, including flushing, and translation of DecodedDurationExceeded into RecordingTooLong are GREEN work. Confirm the new failure reasons in CI before accepting RED; the provisional tolerance needs calibration against actual GREEN behavior.

## PR

[PR #147](https://github.com/HUMANIAM/WebAcademy/pull/147)
