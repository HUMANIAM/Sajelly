# Joint RED — Bounded recording decoding

## Contribution

Designer: declare the incremental normalized frame-decoding boundary. Tester: verify the decoder's duration boundaries using real recordings and control frame requests at the declared boundary.

TC-MEDIA-014 checks rejection of a real 30-second recording with a one-second limit. TC-MEDIA-015 checks exactly three requests for half-second frames: two fit, the third exceeds the limit, and no fourth may be requested. The provisional allocation threshold and third-party interception are removed. Frame requests establish early termination at the declared boundary, not a quantitative memory bound or vendor read-ahead.

VOICE-005 test identifiers follow the first acceptance row that references each case; the tests and verification links were renumbered together. The former 013/011/012 decoder cases are now 011/012/013 respectively. Historical CI and review records retain their original identifiers.

## Handover

The old decode loop remains unchanged in RED; the new frame-decoding contract is declared but not implemented or called. GREEN realizes incremental normalized frame decoding (including resampler flush), counts samples at the target rate, checks the limit before accumulating output, and maps DecodedDurationExceeded into RecordingTooLong. Ensure that rejected output is not returned and the source is closed. Review the vendor integration for incremental consumption without buffering the complete output. The original P1 resource finding remains open for independent rereview and actual GREEN evidence.

An unsupported container is decoded before its format is rejected; if decoding hits the duration limit first, the duration error takes precedence. No policy change is intended.

## PR

[PR #147](https://github.com/HUMANIAM/Sajelly/commit/a6e9dd0ac1db116e94c3ce1e54c7b8c9b32777a4)
