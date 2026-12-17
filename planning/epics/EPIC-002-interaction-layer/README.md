# 🎯 EPIC-002 — Interaction Layer (backend of the first voice-entry slice)

[Epics](../README.md) · [Intent](intent.md)

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | Not recorded |
| 🚦 Status | 🟡 In progress |
| 🚧 Now | Speech Model: requirements approved in [#135](https://github.com/HUMANIAM/Sajelly/commit/1e1e526be1abdebd0162ccab2a9711b65d35dfa9), architecture in [#160](https://github.com/HUMANIAM/Sajelly/commit/d7232899811558bf29e415ccf48f40bc2ad8b562), then a separate low-level design PR ([TASK-023](TASK-023-speech-model-design/task.md)) · Simplifying the review guides ([TASK-030](TASK-030-simplify-review-guides/task.md)) |

## 🌍 Product outcome

Sajelly's backend takes one customer's spoken entry. It checks the recording, understands it with the Speech Model, keeps the draft through spoken corrections and speaks the summary on request. Nothing is saved.

[Product scope](TASK-014-approve-realization-inputs/product.md) · [Analysis](TASK-014-approve-realization-inputs/analysis.md) · [Requirements](../../../docs/requirements/system_requirements.md) · [Architecture](../../../docs/architecture/README.md) · [Backend design](../../../backend/docs/design/README.md)

## 🎯 Scope

### First-slice product scope

| ✅ Included | ⏭️ Deferred |
|---|---|
| Recording checks: size, decoding, duration and container ([VOICE-005](../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information), [AUDIO-001](../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording)) | Durable recording preservation and recovery (VOICE-006) |
| Understand one customer's speech ([SPEECH-MODEL-001](../../../docs/requirements/speech_model.md#speech-model-001--understand-speech), VOICE-001) | Multiple-customer entries |
| Spoken corrections, using the current draft and the model's last question (SPEECH-MODEL-001, VOICE-003, DRAFT-003) | Typed corrections |
| Speak a supplied summary on request ([SPEECH-MODEL-002](../../../docs/requirements/speech_model.md#speech-model-002--generate-speech), VOICE-007) | Sajelly enforces the business and financial rules and helps the user resolve each problem (ENTRY-006) |
| Keep the draft in memory during the session; Cancel ignores late results; Confirm saves nothing (VOICE-005, VOICE-007) | Financial persistence (DRAFT-005), saved-record retrieval and cross-session resume |
| Verification with fake responses and the real OpenAI provider, using recordings without real customer data | [Privacy and user agreement](../../../docs/product_definition.md#privacy-and-user-agreement) requirements and access controls, before real customer use |

**How we deliver**

- 🔀 This epic builds the backend on its own path, following the [registered workflow](../../../ZORBA.md#contribution).
- 🎙️ The Speech Model is checked along the path service → audio decoder → Speech Model → service response.
- 🚫 No broader clarification or recovery workflow in this milestone.

## 🗺️ How the epic is built

Read from bottom to top: an arrow means "is needed by". ✅ done · 🟡 in progress · 🔎 in review · ⚪ planned.

```mermaid
flowchart BT
  T014["✅ TASK-014<br/>Approve intent, Confirm rule, architecture"]
  T015["✅ TASK-015<br/>Backend design and HTTP contract"]
  T016["✅ TASK-016<br/>Audio decoder RED"]
  T017["✅ TASK-017<br/>Audio decoder GREEN"]
  T022["✅ TASK-022<br/>Speech Model intent and product"]
  T025["✅ TASK-025<br/>Speech Model requirements"]
  T023["🔎 TASK-023<br/>Architecture, then low-level design"]
  T024["⚪ TASK-024<br/>Speech Model RED, GREEN, verification"]
  T026["⚪ TASK-026<br/>Session and draft store"]
  T027["⚪ TASK-027<br/>Service: start, correct, speak, cancel"]
  T028["⚪ TASK-028<br/>HTTP API"]
  T029["⚪ TASK-029<br/>Clean up old PRs"]
  T030["🟡 TASK-030<br/>Simplify the review guides"]
  T014 --> T015 --> T016 --> T017 --> T022 --> T025 --> T023
  T023 --> T024 --> T027
  T023 --> T026 --> T027
  T027 --> T028 --> T029
```

🤝 TASK-024 and TASK-026 can run in parallel. TASK-030 improves how we work and needs no other task.

## 📋 Tasks

| Order | Task | Outcome | PR | Status |
|---|---|---|---|---|
| 1 | [TASK-014](TASK-014-approve-realization-inputs/task.md) | Realization inputs approved: intent, Confirm rule, architecture | [#101](https://github.com/HUMANIAM/Sajelly/commit/a50c84753f3663e693b5cddbc92ed46469eb32a6), [#102](https://github.com/HUMANIAM/Sajelly/commit/4cc93bfe1e31732d096991fe0549404c940e2ac1), [#103](https://github.com/HUMANIAM/Sajelly/commit/47b14532d38a465519570825dd6b7efee322684d) | ✅ Done |
| 2 | [TASK-015](TASK-015-backend-design/task.md) | Backend design and HTTP contract | [#105](https://github.com/HUMANIAM/Sajelly/commit/a2b974ac9675121743c4cbeba088d1137aac6dcb), [#111](https://github.com/HUMANIAM/Sajelly/commit/6da2609f47e96d75279921451a8599f3d2e4508b) | ✅ Done |
| 3 | [TASK-016](TASK-016-backend-red-tests/task.md) | Audio decoder RED tests | [#131](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5), [#147](https://github.com/HUMANIAM/Sajelly/commit/a6e9dd0ac1db116e94c3ce1e54c7b8c9b32777a4) | ✅ Done |
| 4 | [TASK-017](TASK-017-backend-audio-decoder-green-tests/task.md) | Audio decoder GREEN and verification | [#131](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5) | ✅ Done |
| 5 | [TASK-022](TASK-022-speech-model-planning/task.md) | Speech Model intent and product | [#153](https://github.com/HUMANIAM/Sajelly/commit/c6645ef4da35046f6e19124152066454fe0de829), [#135](https://github.com/HUMANIAM/Sajelly/commit/1e1e526be1abdebd0162ccab2a9711b65d35dfa9) | ✅ Done |
| 6 | [TASK-025](TASK-025-speech-model-requirements/task.md) | Speech Model requirements and analysis | [#135](https://github.com/HUMANIAM/Sajelly/commit/1e1e526be1abdebd0162ccab2a9711b65d35dfa9) | ✅ Done |
| 7 | [TASK-023](TASK-023-speech-model-design/task.md) | Speech Model architecture, then separate low-level design PR | [#160](https://github.com/HUMANIAM/Sajelly/commit/d7232899811558bf29e415ccf48f40bc2ad8b562); LLD pending | 🟡 In progress |
| 8 | [TASK-024](TASK-024-speech-model-execution/task.md) | Speech Model RED, GREEN and verification | Not yet created | ⚪ Planned |
| 8 | TASK-026 | Voice interaction session and its in-memory draft store | Not yet created | ⚪ Planned |
| 9 | TASK-027 | Service: start, correct, speak and cancel, with the decoder, Speech Model and store | Not yet created | ⚪ Planned |
| 10 | TASK-028 | HTTP API: routes, schema and configuration | Not yet created | ⚪ Planned |
| 11 | [TASK-029](TASK-029-clean-up-old-prs/task.md) | Old PRs closed and their branches deleted | No PR needed | ⚪ Planned |
| Any | [TASK-030](TASK-030-simplify-review-guides/task.md) | Each guide on how we work together does one job, each rule said once | [#161](https://github.com/HUMANIAM/Sajelly/commit/66497dc72e59101000e9604ed60a6812c11b6813) | 🟡 In progress |

A task gets its own file when it starts. The task file holds the details.

## 📌 Decisions made

| Decision | Where |
|---|---|
| The Speech Model keeps stated amounts and gets the current note and its last question; Sajelly owns the money rules | [Speech Model requirements](../../../docs/requirements/speech_model.md), [#135](https://github.com/HUMANIAM/Sajelly/commit/1e1e526be1abdebd0162ccab2a9711b65d35dfa9) |
| The response carries no issues list | [#102](https://github.com/HUMANIAM/Sajelly/commit/4cc93bfe1e31732d096991fe0549404c940e2ac1) |
| Play speaks the summary; a broken model reply is a provider failure, and nothing is stored | [ADR](../../../docs/architecture/adrs/voice-invocation/single-audio-model.md), [#105](https://github.com/HUMANIAM/Sajelly/commit/a2b974ac9675121743c4cbeba088d1137aac6dcb); TASK-023 aligns it with the requirements |
| Tests live outside the shipped package | [Test layout](../../../backend/docs/design/README.md#5-verification), [#105](https://github.com/HUMANIAM/Sajelly/commit/a2b974ac9675121743c4cbeba088d1137aac6dcb), [#142](https://github.com/HUMANIAM/Sajelly/commit/14eb850d06b1015e6e64018819ca16a80c9f99c2) |
| The model is checked two ways. Integration tests use a stub with realistic answers, in every CI run. A small system test calls the real OpenAI provider, in a nightly job. | Ibrahim, 2026-12-11; TASK-024 designs the tests |

## ❓ Open questions

None right now.

| Question | Asked by | Answered by | Status |
|---|---|---|---|

## ✅ Definition of Done

- [ ] Backend outcome shown end to end: a recording in, a note and a spoken summary out, nothing saved.
- [ ] In-scope requirements verified, with test links in their Verification columns.
- [ ] All tasks done, cleanup included.
- [ ] Contributor accepts the verification report of each backend capability.
