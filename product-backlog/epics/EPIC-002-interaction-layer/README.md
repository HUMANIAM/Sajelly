# EPIC-002 — Interaction Layer (first voice-entry slice)

Deliver the approved first slice: record → send → review → play → correct by voice → acknowledge, with nothing saved. Backend and frontend are realized on independent paths and then integrated, following the [realization workflow](../../../ai_assistant/workflow/realization/README.md).

**Sources:**
- [Activity](../../../ai_assistant/activities/feature/interaction-layer/): intent, product scope, analysis, architecture
- [Requirements](../../../docs/requirements/system_requirements.md)
- [Architecture](../../../docs/architecture/README.md)

This epic follows the [epic template](../../epic_template.md). Each task follows the [task template](../../task_template.md). A task gets its own file in [`tasks/`](tasks/), with acceptance criteria and a Definition of Done, when it starts.

## Roles

| Role | Played by |
| --- | --- |
| Contributor | Ibrahim. Authorizes each task and handover, accepts verification reports, merges. |
| Designer, Tester, Implementer | The Contributor, hands-on, with an agent session in that role. The Contributor approves specialist decisions. |
| Zorba | The assistant. Prepares handovers, routes questions, gives the second review, publishes PRs on request, presents evidence, and closes superseded PRs once authorized. |

## Tasks

| ID | Outcome | Depends on | Linked PRs | Carries / closes | Status |
| --- | --- | --- | --- | --- | --- |
| [TASK-014](tasks/TASK-014-approve-realization-inputs.md) | Realization inputs approved: intent, Confirm acceptance condition, architecture | — | [#101](https://github.com/HUMANIAM/WebAcademy/pull/101) (intent), [#102](https://github.com/HUMANIAM/WebAcademy/pull/102) (Confirm condition, missing details), [#103](https://github.com/HUMANIAM/WebAcademy/pull/103) (architecture review) | — | `done` |
| [TASK-015](tasks/TASK-015-backend-design.md) | Backend low-level design (owns the HTTP contract) | TASK-014 | [#105](https://github.com/HUMANIAM/WebAcademy/pull/105) (design), [#111](https://github.com/HUMANIAM/WebAcademy/pull/111) (code contracts) | Carries design facts from [#57](https://github.com/HUMANIAM/WebAcademy/pull/57) and the feasibility note from [#70](https://github.com/HUMANIAM/WebAcademy/pull/70) | `done` |
| [TASK-016](tasks/TASK-016-backend-red-tests.md) | Backend audio decoder RED tests | TASK-015 | [#131](https://github.com/HUMANIAM/WebAcademy/pull/131), [#147](https://github.com/HUMANIAM/WebAcademy/pull/147) | — | `done` |
| [TASK-017](tasks/TASK-017-backend-audio-decoder-green-tests.md) | Backend audio decoder GREEN tests and verification | TASK-016 | [#131](https://github.com/HUMANIAM/WebAcademy/pull/131) | — | `done` |
| [TASK-022](tasks/TASK-022-speech-model-planning.md) | Speech Model — planning | TASK-017 | [#153](https://github.com/HUMANIAM/WebAcademy/pull/153), [#135](https://github.com/HUMANIAM/WebAcademy/pull/135) | — | 🟡 `in-progress` |
| [TASK-023](tasks/TASK-023-speech-model-design.md) | Speech Model — architecture and low-level design | TASK-022 | To determine | Identifies relevant contracts from [#127](https://github.com/HUMANIAM/WebAcademy/pull/127) | ⚪ `planned` |
| [TASK-024](tasks/TASK-024-speech-model-execution.md) | Speech Model — RED, GREEN and verification | TASK-023 | [#135](https://github.com/HUMANIAM/WebAcademy/pull/135); RED delivery to confirm | Reuses relevant tests from [#115](https://github.com/HUMANIAM/WebAcademy/pull/115) | ⚪ `planned` |
| TASK-018 | `frontend-design.md` referencing TASK-015's contract | TASK-015 | — | Closes [#82](https://github.com/HUMANIAM/WebAcademy/pull/82) | `planned` |
| TASK-019 | Frontend RED tests | TASK-018 | — | Closes [#83](https://github.com/HUMANIAM/WebAcademy/pull/83), [#84](https://github.com/HUMANIAM/WebAcademy/pull/84), [#85](https://github.com/HUMANIAM/WebAcademy/pull/85), [#86](https://github.com/HUMANIAM/WebAcademy/pull/86), [#87](https://github.com/HUMANIAM/WebAcademy/pull/87) | `planned` |
| TASK-020 | Frontend GREEN with `frontend-verification-report.md` | TASK-019 | — | Closes [#88](https://github.com/HUMANIAM/WebAcademy/pull/88), [#89](https://github.com/HUMANIAM/WebAcademy/pull/89), [#90](https://github.com/HUMANIAM/WebAcademy/pull/90) | `planned` |
| TASK-021 | Integration: end-to-end tests against the real backend, mock removed | Completed backend and TASK-020 | — | — | `planned` |

Backend realization proceeds one capability at a time. TASK-016 and TASK-017 cover only the audio decoder and recording validation. Their completed work merged in [#131](https://github.com/HUMANIAM/WebAcademy/pull/131). Current traceability: [AUDIO-001](../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording) and [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information). The Speech Model proceeds sequentially through planning (TASK-022), design (TASK-023) and execution (TASK-024). Review planning before starting design; decide the detailed delivery breakdown at the next phase. [#127](https://github.com/HUMANIAM/WebAcademy/pull/127) and [#115](https://github.com/HUMANIAM/WebAcademy/pull/115) retain the contracts and tests for other capabilities; only relevant Speech Model work is carried forward. The remaining backend capabilities (proposal store, service, HTTP and their verification) will receive focused tasks when started. The previous broad tasks' carry-over obligations for [#57](https://github.com/HUMANIAM/WebAcademy/pull/57), [#62](https://github.com/HUMANIAM/WebAcademy/pull/62), [#68](https://github.com/HUMANIAM/WebAcademy/pull/68) and [#70](https://github.com/HUMANIAM/WebAcademy/pull/70) remain to be accounted for by those capabilities; completion of the decoder does not close them. Integration requires the complete backend, not just TASK-017.

Old-PR content that no task carries is superseded by `main`, or goes to its owner: requirement edits to the System Analyst, the ADR rewrite to the Architect. Every closing comment names where each part went.

## Open questions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| How is the spoken summary produced, and what does the user hear when the model returns a malformed function call? | Designer (TASK-015) | The model writes the summary with each note or question. The same audio model speaks it only when the user taps Play (`/speak`). A malformed call is a provider failure: 502, nothing stored, with a plain-language message ([design](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md), [#105](https://github.com/HUMANIAM/WebAcademy/pull/105)). |
| Does the response carry an `issues` list (DRAFT-002)? | System Analyst (TASK-014) | No. A detail the user did not provide is shown as «غير محدد»; resolving incomplete details stays deferred with SPEECH-004 ([VOICE-007](../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback), [analysis](../../../ai_assistant/activities/feature/interaction-layer/analysis.md#changes-and-exclusions), [#102](https://github.com/HUMANIAM/WebAcademy/pull/102)). |
| How is the Speech Model adapter verified in CI without a live provider or intrusive vendor mocks? | Designer and Tester (TASK-023 / TASK-024) | Open |
| Which folders hold each test level? | Tester with Designer (TASK-015) | Every test lives in `test/`, outside the shipped package: unit and component tests in `test/speech_entry/unit/` and `test/speech_entry/component/`, integration and system tests in `test/integration/` and `test/system/` ([design](../../../backend/docs/design/README.md[#5](https://github.com/HUMANIAM/WebAcademy/pull/5)-verification), [#105](https://github.com/HUMANIAM/WebAcademy/pull/105), [#142](https://github.com/HUMANIAM/WebAcademy/pull/142)). |

## Done

The epic is done when all of the following hold:

- The intent's completion conditions are demonstrated.
- Every covered acceptance criterion lists its test cases in its Verification column.
- The Contributor has accepted the verification reports for every backend capability, TASK-020 and TASK-021.
- Every superseded PR is closed with a carry-over note.
