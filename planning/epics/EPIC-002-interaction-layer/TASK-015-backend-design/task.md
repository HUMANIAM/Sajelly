# TASK-015 — Backend low-level design

## Metadata

| Field | Value |
|---|---|
| **ID** | `TASK-015` |
| **Type** | `docs` |
| **Status** | `done` |
| **Epic** | `EPIC-002` — [Interaction Layer](../README.md) |
| **Feature** | `None` (the slice is not decomposed into features) |
| **Dependencies** | `TASK-014` |
| **Owner** | Contributor, as Designer with an agent session in that role ([epic roles](../README.md#roles)); Zorba coordinates and gives the second review |

## Purpose

**Why is this task needed?**

The backend path starts with a low-level design ([realization workflow, PR 1](../../../../ai_assistant/workflow/README.md#-design)). The Tester writes RED tests against it, and the frontend design references its HTTP contract. The [architecture review](../../../../ai_assistant/activities/feature/interaction-layer/architecture.md#open-items) routed three design items here, and the epic has two open questions for the Designer.

## Scope

**In scope**
- The [low-level design](../../../../backend/docs/design/README.md) in project documentation, with PlantUML diagrams, physical structure and contracts, including the HTTP contract agreed with the Contributor.
- The activity's `design.md`: the Designer's handover, linking upstream to the intent and architecture and downstream to the design.
- Provider feasibility for the settled single audio model with function calling.
- Where each test level lives, decided with the Tester.
- Answers to the architecture's three design items and the epic's open Designer questions.
- A record of the backend knowledge carried from #57, #68 and #70, or the reason it was dropped.

**Out of scope**
- Tests, code or configuration changes (TASK-016 and TASK-017).
- The frontend design (TASK-018).
- Changing the agreed HTTP contract, requirements or architecture.

## Acceptance Criteria

- [x] **AC-1: the design is project documentation with a handover**
  - **Given** the approved inputs ([intent](../../../../ai_assistant/activities/feature/interaction-layer/intent.md), [analysis](../../../../ai_assistant/activities/feature/interaction-layer/analysis.md), [architecture](../../../../docs/architecture/interaction_service.md))
  - **When** a reader opens `backend/docs/design/README.md`
  - **Then** it links the in-scope requirements, gives each planned file one responsibility, and shows the classes and the flows in PlantUML sources beside it
  - **And** the activity's `design.md` links upstream to the approved inputs and downstream to the design.
- [x] **AC-2: the HTTP contract is defined and agreed**
  - **Given** the contract agreed with the Contributor in #82 as the starting point
  - **When** a reader opens the design
  - **Then** every endpoint, request, response body and status is defined, each failure with a human message
  - **And** every change from #82 is recorded with the Contributor's agreement.
- [x] **AC-3: the provider and the spoken summary are designed**
  - **Given** the settled single audio model with function calling
  - **When** a reader opens the design
  - **Then** it states the provider facts the design relies on, how the spoken summary is produced, and what the user gets when the model returns a malformed function call
  - **And** the epic's open question is answered.
- [x] **AC-4: each test level has a home**
  - **Given** the unit, component, integration and system levels
  - **When** a reader opens the design
  - **Then** each level has a folder and an example of what it verifies
  - **And** the epic's open question is answered.
- [x] **AC-5: the architecture's design items are answered**
  - **Given** the three Designer items in the [architecture](../../../../ai_assistant/activities/feature/interaction-layer/architecture.md#open-items)
  - **When** a reader opens the design
  - **Then** cancellation, the lifetime of temporary proposal state and the server-side duration check each have a design decision.
- [x] **AC-6: old knowledge is carried or dropped on purpose**
  - **Given** the TASK-015 items from #57, #68 and #70
  - **When** a reader opens the activity's `design.md`
  - **Then** each item is carried into the design or a named later task, or dropped with a reason.

## Impact & Traceability

- **Requirements:** VOICE-001, VOICE-003, VOICE-005, VOICE-007, DRAFT-002 and DRAFT-003 ([voice interaction](../../../../docs/requirements/voice_interaction.md), [drafts](../../../../docs/requirements/drafts.md)); SALE-002 and SALE-003 for the balance ([sales](../../../../docs/requirements/sales.md)).
- **Affected artifacts:** the [low-level design](../../../../backend/docs/design/README.md) and its diagrams; the activity's `design.md` handover; the epic and this task.
- **Design references:** [Interaction Layer architecture](../../../../docs/architecture/interaction_service.md), [provider ADR](../../../../docs/architecture/adrs/voice-invocation/provider-boundaries.md).
- **Risks / compatibility considerations:** the native audio model's extraction accuracy has never been measured. The design keeps it visible and does not claim it.

## Verification Plan

- **Tests:** not applicable; this task changes documentation only. The design names the planned tests for TASK-016.
- **Other evidence:**
  - every acceptance criterion checked against the text
  - relative links resolve
  - PlantUML sources reviewed by the Contributor, who renders the images
  - the PR body matches the [PR guide](https://github.com/HUMANIAM/WebAcademy/blob/af36021cea9d55f74cab288d1ba93d96d1c10f9f/Sajelly/ai_assistant/guides/pr_description_guide.md)

## Definition of Done

- [x] AC-1 to AC-6 are met in the merged text.
- [x] Every PR is linked under Delivery and in the [epic's task table](../README.md#tasks).
- [x] Commits and PRs reference `TASK-015`.
- [x] The Contributor has reviewed the design; every finding is answered and the PR is merged.
- [x] The task status is `done`, and TASK-016 and TASK-018 are unblocked.

## Delivery

- **PR slices:**

  | Slice | Outcome | Depends on | Reviewer focus |
  | --- | --- | --- | --- |
  | Backend design | `backend/docs/design/` with its PlantUML sources, the ADRs, and the activity's `design.md` handover | none | HTTP contract fidelity, cancellation, summary production, test locations |
  | Code contracts | The `speech_entry` modules with documented public APIs and no behavior; `app.py` and `pyproject.toml` wired to them | Backend design | Docstring contracts against the design, CI and coverage |

- **PRs:** Backend design: [#105](https://github.com/HUMANIAM/WebAcademy/pull/105). Code contracts: [#111](https://github.com/HUMANIAM/WebAcademy/pull/111), stacked on #105.
- **Verification evidence:** `sajelly-backend-ci` passed on both PRs; the code contracts ran 5 tests at 96.50% coverage ([run](https://github.com/HUMANIAM/WebAcademy/actions/runs/46460054803)).
- **Notes / decisions:** Five review cycles on #105 settled the contract, the ADRs and where the design lives ([handover](../../../../ai_assistant/activities/feature/interaction-layer/design.md#contributors-decisions)). The design was split into a design PR without code and a code-contracts PR, now the Designer's rule (#113). Done on 2026-11-30.
