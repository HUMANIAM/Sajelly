# 🧪 Speech Model test design

**Menna · Tester · 2026-12-12**
[TASK-024](../../../../product-backlog/epics/EPIC-002-interaction-layer/tasks/TASK-024-speech-model-execution.md) · [Approved intent](intent.md) · [Design handover](design.md)

## Ready for review

The [verification report](verification-report.md) maps the 16 acceptance rows to planned cases and adds five component and integration checks. All RED and GREEN cells are unexecuted. The Realization Engineer can implement the approved scenarios after review.

## Decisions before execution

- **Contributor and System Analyst:** Supply approved name parts, identifying notes and permitted product comparisons for the four fixtures. The existing full names, products and financial values remain the reference. Review fixture provenance before sending recordings to an external provider.
- **System Analyst and Designer:** The financial explanation requirement needs a validation finding as input. The public design currently carries only the note and previous reply. The [agreed milestone](analysis.md) defers full financial clarification. Keep that case deferred until the input and milestone are agreed.
- **Designer and Tester:** Confirm a supported model/voice pairing and choose the reference recording for the configured-voice case. The default configuration alone cannot establish voice fidelity.

## Handover to realization

Start with deterministic cases for the adapter, stub and service path. Reuse the decoder’s [existing verification](../interaction-layer/verification-report/audio_decoder.md). [PR #115](https://github.com/HUMANIAM/WebAcademy/pull/115) provides earlier fixture and correction tests; adapt their assertions to the current whole-note contract. The [design handover](design.md) identifies the earlier scripted stub and its cancellation hook. Use the [merged scope from #135](https://github.com/HUMANIAM/WebAcademy/pull/135) for the boundary between interpretation and financial validation.

For live checks, retain each actual reply, proposed note or MP3 and the listener’s assessment. An absent credential or unavailable provider leaves accuracy unverified. Record execution evidence on the tested revision when available.
