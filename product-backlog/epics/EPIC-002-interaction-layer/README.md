# 🎯 EPIC-002 — Interaction Layer (first voice-entry slice)

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | Not recorded |
| 🚦 Status | 🟡 In progress |

## 🌍 Product outcome

The workshop owner can record, send, review, play and correct one customer's entry by voice, then acknowledge the result without saving a business record.

[Product scope](../../../ai_assistant/activities/feature/interaction-layer/product.md) · [Analysis](../../../ai_assistant/activities/feature/interaction-layer/analysis.md) · [Requirements](../../../docs/requirements/system_requirements.md) · [Architecture](../../../docs/architecture/README.md)

## 🎯 Scope

### First-slice product scope

| ✅ Included | ⏭️ Deferred |
|---|---|
| Record, pause/resume, send, processing and cancel/discard (VOICE-005) | Durable recording preservation and recovery (VOICE-006) |
| Understand one customer's spoken information (VOICE-001) | Multiple-customer entries |
| Visual review and on-demand Play/Replay (DRAFT-002, VOICE-007); unspecified details shown as «غير محدد» | Full incomplete/invalid-detail resolution (SPEECH-004), structured issue list |
| Spoken corrections (VOICE-003, DRAFT-003) | Typed corrections |
| Confirm acknowledgement (VOICE-007), no save | Financial persistence (DRAFT-005), saved-record retrieval and cross-session resume |
| Speech Model verification with representative recordings, fake model responses and the real OpenAI provider | [Privacy and User Agreement](../../../docs/product_definition.md#privacy-and-user-agreement) captured at product level; requirements and realization deferred with access controls before real customer use |

The current Speech Model task verifies the service → audio decoder → Speech Model → service response pipeline. Use representative recordings without identifiable customer data; exercise the real provider, not only a stub.

Backend and frontend are realized independently, then integrated using the [realization workflow](../../../ai_assistant/workflow/realization/README.md). No broader clarification or recovery workflow is added by this milestone; model-level failure reporting and financial interpretation boundaries are defined for review in [#135](https://github.com/HUMANIAM/WebAcademy/pull/135).

## 📋 Tasks

| Task | Outcome | PR | Status |
|---|---|---|---|
| [TASK-014](tasks/TASK-014-approve-realization-inputs.md) | Realization inputs approved: intent, Confirm acceptance condition, architecture | [#101](https://github.com/HUMANIAM/WebAcademy/pull/101) (intent), [#102](https://github.com/HUMANIAM/WebAcademy/pull/102) (Confirm condition, missing details), [#103](https://github.com/HUMANIAM/WebAcademy/pull/103) (architecture review) | ✅ `done` |
| [TASK-015](tasks/TASK-015-backend-design.md) | Backend low-level design (owns the HTTP contract) | [#105](https://github.com/HUMANIAM/WebAcademy/pull/105) (design), [#111](https://github.com/HUMANIAM/WebAcademy/pull/111) (code contracts) | ✅ `done` |
| [TASK-016](tasks/TASK-016-backend-red-tests.md) | Backend audio decoder RED tests | [#131](https://github.com/HUMANIAM/WebAcademy/pull/131), [#147](https://github.com/HUMANIAM/WebAcademy/pull/147) | ✅ `done` |
| [TASK-017](tasks/TASK-017-backend-audio-decoder-green-tests.md) | Backend audio decoder GREEN tests and verification | [#131](https://github.com/HUMANIAM/WebAcademy/pull/131) | ✅ `done` |
| [TASK-022](tasks/TASK-022-speech-model-planning.md) | Speech Model — intent and product planning | [#153](https://github.com/HUMANIAM/WebAcademy/pull/153), [#135](https://github.com/HUMANIAM/WebAcademy/pull/135) | ✅ `done` |
| [TASK-025](tasks/TASK-025-speech-model-requirements.md) | Speech Model — requirements and analysis | [#135](https://github.com/HUMANIAM/WebAcademy/pull/135) | 🔎 `in-review` |
| [TASK-023](tasks/TASK-023-speech-model-design.md) | Speech Model — architecture and low-level design | Not yet created | ⚪ `planned` |
| [TASK-024](tasks/TASK-024-speech-model-execution.md) | Speech Model — RED, GREEN and verification | Not yet created | ⚪ `planned` |
| TASK-018 | `frontend-design.md` referencing TASK-015's contract | — | ⚪ `planned` |
| TASK-019 | Frontend RED tests | — | ⚪ `planned` |
| TASK-020 | Frontend GREEN with `frontend-verification-report.md` | — | ⚪ `planned` |
| TASK-021 | Integration: end-to-end tests against the real backend, mock removed | — | ⚪ `planned` |

**Delivery dependencies and carry-over:** TASK-014 → 015 → 016 → 017 → 022 → 025 → 023 → 024. The decoder is complete ([#131](https://github.com/HUMANIAM/WebAcademy/pull/131); [AUDIO-001](../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording), [VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)). Remaining backend tasks (proposal store, service, HTTP and verification) are planned when started. TASK-015 → 018 → 019 → 020; TASK-021 needs the complete backend and TASK-020.

- TASK-015 carries design facts from [#57](https://github.com/HUMANIAM/WebAcademy/pull/57) and feasibility from [#70](https://github.com/HUMANIAM/WebAcademy/pull/70).
- TASK-023 and TASK-024 carry only relevant model contracts/tests from [#127](https://github.com/HUMANIAM/WebAcademy/pull/127) and [#115](https://github.com/HUMANIAM/WebAcademy/pull/115); remaining contracts/tests stay with their owners. Earlier stub work on [#135](https://github.com/HUMANIAM/WebAcademy/pull/135) is accounted for in execution, not merged as planning. Prior obligations from [#57](https://github.com/HUMANIAM/WebAcademy/pull/57), [#62](https://github.com/HUMANIAM/WebAcademy/pull/62), [#68](https://github.com/HUMANIAM/WebAcademy/pull/68) and [#70](https://github.com/HUMANIAM/WebAcademy/pull/70) are not closed by decoder completion.
- TASK-018 closes [#82](https://github.com/HUMANIAM/WebAcademy/pull/82); TASK-019 closes [#83](https://github.com/HUMANIAM/WebAcademy/pull/83), [#84](https://github.com/HUMANIAM/WebAcademy/pull/84), [#85](https://github.com/HUMANIAM/WebAcademy/pull/85), [#86](https://github.com/HUMANIAM/WebAcademy/pull/86), [#87](https://github.com/HUMANIAM/WebAcademy/pull/87); TASK-020 closes [#88](https://github.com/HUMANIAM/WebAcademy/pull/88), [#89](https://github.com/HUMANIAM/WebAcademy/pull/89), [#90](https://github.com/HUMANIAM/WebAcademy/pull/90) after accounting for the work. Uncarried content is superseded by main or routed to the responsible owner; closing comments identify where it went.

## ❓ Open decisions

- **Review:** Ibrahim approved the Speech Model-only scope and privacy deferral on 2026-12-11. Final rereview in [#135](https://github.com/HUMANIAM/WebAcademy/pull/135).
- **Designer / Tester:** How is the model adapter verified in CI without a live provider or intrusive vendor mocks? (TASK-023 / TASK-024)

Existing decisions: no `issues` list ([#102](https://github.com/HUMANIAM/WebAcademy/pull/102)); Play requests speech from the summary, malformed model call is a provider failure with no stored result ([ADR](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md), [#105](https://github.com/HUMANIAM/WebAcademy/pull/105); subject to current review); tests live outside the shipped package in the documented [test layout](../../../backend/docs/design/README.md#5-verification) ([#105](https://github.com/HUMANIAM/WebAcademy/pull/105), [#142](https://github.com/HUMANIAM/WebAcademy/pull/142)).

## ✅ Definition of Done

- [ ] Product outcome and intent completion conditions demonstrated end to end.
- [ ] In-scope requirements verified, with test links in the Verification columns.
- [ ] All required tasks completed.
- [ ] Contributor accepts verification reports for each backend capability, frontend and integration.
- [ ] Superseded PRs closed with carry-over notes.
