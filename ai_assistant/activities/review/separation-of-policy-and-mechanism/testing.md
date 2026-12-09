# Joint RED — Bounded recording decoding

## Contribution

Designer: align the public media target, duration parameter, returned audio and domain error with the accepted design. Tester: align existing duration and explanation cases; add TC-MEDIA-014 against the real PyAV-backed public capability.

The regression uses a 30-second compressed recording and a five-sample duration limit (10 PCM bytes). Python-traced peak must not exceed the limit plus a provisional 256 KiB overhead allowance. The fixture is constructed before tracing. The test addresses output accumulation, not total process memory or native allocation. Native allocation measurement remains separate; the earlier subprocess experiment did not measure it.

## Handover

The old decode loop deliberately remains unbounded in RED. Duration enforcement, including flushing, and translation of DecodedDurationExceeded into RecordingTooLong are GREEN work. Confirm the new failure reasons in CI before accepting RED; the provisional tolerance needs calibration against actual GREEN behavior.

## PR

[PR #147](https://github.com/HUMANIAM/WebAcademy/pull/147)
