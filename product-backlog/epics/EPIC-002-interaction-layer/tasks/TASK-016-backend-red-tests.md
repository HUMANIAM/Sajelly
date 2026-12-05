# TASK-016 — Backend RED tests

## Metadata

| Field | Value |
|---|---|
| **ID** | `TASK-016` |
| **Type** | `test` |
| **Status** | `in-progress` |
| **Epic** | `EPIC-002` — [Interaction Layer](../README.md) |
| **Feature** | `None` (the slice is not decomposed into features) |
| **Dependencies** | `TASK-015` |
| **Owner** | Contributor, as Tester with an agent session in that role ([epic roles](../README.md#roles)); Zorba coordinates and gives the second review |

## Purpose

**Why is this task needed?**

The backend's design and its documented code contracts are merged ([design](../../../../backend/docs/design/README.md), [`src/speech_entry/`](../../../../backend/src/speech_entry/)). Before any behavior is written, the Tester turns the in-scope requirements into executable tests that exercise those contracts, and shows that they fail for the right reason ([realization workflow, PR 2](../../../../ai_assistant/workflow/realization/README.md#pr-2--red-tests-linked-to-requirements-tester)). These tests then define "done" for the Implementer in TASK-017.

## Scope

**In scope**
- **Test cases at four levels,** in the locations from the [design's verification table](../../../../backend/docs/design/README.md#5-verification). Each test exercises a public contract of `speech_entry` or the HTTP contract, never internals:
  - **unit:** `test/speech_entry/unit/`
  - **component:** `test/speech_entry/component/`
  - **integration:** `test/integration/`
  - **system:** `test/system/`
- **Test configuration:**
  - tests and their helpers stay in `test/`, outside the shipped package; pytest runs them against the installed package, and TC-PACKAGE-001 and -002 check that ([#142](https://github.com/HUMANIAM/WebAcademy/pull/142))
  - test helpers go in the `test_support` package (`test/test_support/`), as the media tests' recordings do, not in top-level modules
  - the health test moves to `test/system/`
  - the [quality gates guide](../../../../ai_assistant/guides/quality_gates.md) links to where the workflow, the configuration and the design define the gates and the test layout, without copying them
- **The test double:** `FakeAudioModel` is realized to its [documented contract](../../../../backend/src/speech_entry/fake_audio_model.py), because the component and system tests depend on it. Nothing else in `src/` gains behavior.
- **Links in both directions:**
  - each test carries `@pytest.mark.requirement(...)` and `@pytest.mark.id("TC-…")` ([test case format](../../../../ai_assistant/roles/testing.md#test-case-format))
  - each covered acceptance criterion in [`voice_interaction.md`](../../../../docs/requirements/voice_interaction.md), [`drafts.md`](../../../../docs/requirements/drafts.md) and [`sales.md`](../../../../docs/requirements/sales.md) ends with `Tests: TC-…`
- **Carried scenarios** ([handover](../../../../ai_assistant/activities/feature/interaction-layer/design.md#carried-from-earlier-prs)):
  - from #62: TC-VOICE-003-01, -03, -04 and -06, reworded to the flat note
  - from #70: the component, system and real-provider scenarios, re-keyed to VOICE and DRAFT IDs and to 240 s

**Out of scope**
- Any behavior in `src/speech_entry/` other than `FakeAudioModel` (TASK-017).
- Client behavior: recording controls, Processing, playback, «غير محدد» on screen and the Confirm message. These are verified by the frontend tests (TASK-019).
- Acceptance criteria the slice excludes: VOICE-003's resume and typed correction, VOICE-004, VOICE-006, and DRAFT-005 persistence.

## Acceptance Criteria

- [ ] **AC-1: every in-scope backend criterion has a test case**
  - **Given** the requirements selected in the [analysis](../../../../ai_assistant/activities/feature/interaction-layer/analysis.md#applicable-requirements)
  - **When** a reader follows each backend-observable acceptance criterion of VOICE-001, VOICE-003, VOICE-005, VOICE-007, DRAFT-002, DRAFT-003 and SALE-002
  - **Then** it ends with `Tests: TC-…`, and each named test carries that requirement ID
  - **And** each criterion left uncovered is listed with its reason (client-side, or excluded from the slice).
- [ ] **AC-2: the tests exercise the published design**
  - **Given** the [HTTP contract](../../../../backend/docs/design/README.md#4-http-contract) and the documented code contracts
  - **When** the tests run
  - **Then** the system tests drive the three endpoints and check every status in the contract, with a `detail` that names its context
  - **And** the component tests drive `ProposalService` with `FakeAudioModel`
  - **And** the unit tests check one rule each: balance, store revisions and eviction, size and duration limits, messages.
- [ ] **AC-3: real-provider evidence is honest**
  - **Given** the four [voice-entry fixtures](../../../../product-backlog/data/voice_entry/audio_transcript.json)
  - **When** the integration tests run without `OPENAI_API_KEY`
  - **Then** they are skipped with that reason, never reported as passed
  - **And** with a key, each fixture's actual and expected fields and every mismatch are reported; expected values never reach the model, and the fixtures use the contract's field names, so no key is mapped and no value is normalized.
- [ ] **AC-4: RED is meaningful**
  - **Given** the contracts without behavior
  - **When** CI runs the tests
  - **Then** they fail on missing behavior (`NotImplementedError` in the service, or a 500 instead of the contracted status), not on imports, collection or configuration
  - **And** lint, format, static analysis and both security gates pass.

## Impact & Traceability

- **Requirements:** VOICE-001, VOICE-003, VOICE-005, VOICE-007, DRAFT-002, DRAFT-003, SALE-002 ([voice interaction](../../../../docs/requirements/voice_interaction.md), [drafts](../../../../docs/requirements/drafts.md), [sales](../../../../docs/requirements/sales.md)).
- **Affected artifacts:**
  - test files at the four levels
  - `FakeAudioModel`
  - `pyproject.toml`
  - the quality gates guide
  - the three requirement files (`Tests:` lines only; the System Analyst reviews them)
  - the voice-entry fixtures, whose keys take the contract's names (`customer_name`, `remaining`)
- **Design references:** [backend design](../../../../backend/docs/design/README.md), [single audio model](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md), [recording checks](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md), [temporary proposals](../../../../docs/architecture/adrs/drafts/temporary-proposals.md).
- **Risks / compatibility considerations:**
  - RED tests make the tests gate fail by design (see the open question).
  - The boundary recordings are generated with PyAV inside the tests, which needs `av` as a test dependency.

## Verification Plan

- **Tests:** the tests themselves; RED shown by a CI run on the PR.
- **Other evidence:**
  - every `Tests:` line resolves to a test ID that exists
  - every in-scope criterion is either linked or listed as uncovered with a reason

## Definition of Done

- [ ] AC-1 to AC-4 are met on the published revision.
- [ ] The System Analyst has reviewed the `Tests:` lines.
- [ ] Commits and PRs reference `TASK-016`.
- [ ] The Contributor has reviewed the RED PR; every finding is answered.
- [ ] TASK-017 can start from the RED tests.

## Open questions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| RED tests fail the tests gate. Should the RED PR stay open and merge together with the GREEN PR stacked on it, so `main` never turns red? The alternative is marking the tests `xfail(strict=True)`, but then GREEN would have to edit the test files to remove the markers. | Contributor | |

## Delivery

- **PR slices:**

  | Slice | Outcome | Depends on | Reviewer focus |
  | --- | --- | --- | --- |
  | Backend RED tests | Test cases at four levels, linked both ways, failing for missing behavior | none | Coverage of each criterion, tests through public contracts, meaningful RED |

- **PRs:** Task definition: [#114](https://github.com/HUMANIAM/WebAcademy/pull/114). Backend RED tests: planned.
- **Verification evidence:** —
- **Notes / decisions:** —
