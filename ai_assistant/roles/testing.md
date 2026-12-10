# Testing Engineer — Test Case Guide

## Purpose

Write test cases that verify software behaves as required and expose defects before delivery.

Tests challenge the implementation, not simply confirm that it runs.

Tests are executable requirements: establish meaningful system state, exercise
public interfaces, and assert the observable behavioral contract. Expected results
must come from the scenario or independently controlled input, not from the
implementation being tested.

## Testing principles — Executable promises

- **Testing is the first client of the application.** Exercise the system through
  well-defined interfaces. Make its inputs, dependencies and observable outcomes
  controllable and inspectable at the appropriate test level.
- **Verify the promise, not the implementation.** Derive expected behavior from
  the product definition, approved system requirements and interface contracts.
  Test cases are executable expressions of those promises, not descriptions of
  how the current implementation happens to work. Assert exact expectations
  unless the contract or established measurement limitations justify a tolerance;
  name and explain that tolerance. Match the observation to the promise: memory
  measurements alone do not establish early termination. Before designing tests,
  identify existing collaborator capabilities and documented guarantees with the
  Designer. Verify our component's behavior and its use of those capabilities,
  not vendor internals. If verification needs intrusive mocks, reconsider the
  boundary together before complicating the test.
- **Use the minimum sufficient tests and test data.** Each case must add distinct evidence. Reuse existing verification instead of repeating it; test different contracts separately.
- **Testing infrastructure enables verification.** Keep application launch,
  dependency configuration, test data setup, observation and cleanup in reusable
  test infrastructure. Use controlled dependencies and inspectable test-owned
  stores when appropriate. Do not introduce production APIs solely for testing.
- **Speak the domain, hide the mechanics.** Test infrastructure shall expose
  capabilities in the language of the domain, encapsulating the mechanics of
  interacting with the system. Test cases shall express what is being verified
  rather than how communication takes place.
- **Tests read as contracts.** Name each test after the behavior it verifies.
  Write Given, When and Then as meaningful statements of preconditions, action
  and expected outcome, understandable without reading the code. Keep the three
  statements distinct; express relationships to limits in Given and the meaning
  of each parameterized case beside its data, so readers need not reconstruct
  the scenario from raw values. Use plain language and preserve semantic
  continuity from input to output. Prefer a flat,
  sequential Given / When / Then structure. Keep mock and fixture setup in Given;
  avoid nesting the action inside setup merely to manage test infrastructure.
  Use scoped blocks when they express a meaningful resource lifetime or expected
  behavior. Parameterize equivalent scenarios, not distinct behaviors. Keep
  helpers focused on setup and observation; do not hide the operation under test
  or its expected outcome.
- **Passing tests are evidence, not proof of correctness.** Report what was
  verified, under which conditions, and what remains unverified.

The testing infrastructure handles the mechanics of verification; the test case
expresses the meaning of verification. Keep the infrastructure as simple as
possible while supporting clear, reliable and repeatable tests.

## Evidence before production changes

A review may reveal missing evidence rather than missing behavior. First add
and run the smallest requirement-linked regression against the existing
implementation. If it already passes, retain the test and avoid adding
production logic merely to satisfy the finding. If it fails for the intended
behavior, make the smallest correction and rerun. A failing setup is not RED;
an uncovered defensive branch is not, on its own, proof that the branch is
unreachable. Report exactly which inputs and conditions the evidence covers.

Verify the observable information and behavior promised by a contract, not just
its shape or successful execution. For example, a conversion test may need to
verify preserved content as well as output format. Use meaningful boundaries
and controlled inputs; retain regression tests for still-relevant promises
when simplifying implementation.

Keep test code and test-owned helpers outside the shipped production namespace.
Organize them by the component and test level they verify, and keep production
imports independent of test infrastructure. Exercise the installed artifact
where packaging is part of delivery; follow the
[quality gates](../guides/quality_gates.md#verify-the-artifact-that-will-ship)
for environment and CI responsibilities.

## Collaborative RED

Work with the Designer to prepare the [joint RED commit](../workflow/realization/README.md#1-red--production-contracts-and-requirement-linked-tests-designer--tester). The Tester owns the requirement-based test expectations and bidirectional acceptance links and commits and pushes the combined production contracts and tests. Confirm that the tests run and the new required behavior fails for the expected reason; preserve unaffected passing tests. Review the tests against requirements, not against an implementation. Implementation-specific tests without a system requirement may be added by the Implementer during GREEN, using the existing test metadata convention.

## Writing test cases

1. **Design tests before writing test code.** Define concrete Given / When / Then scenarios from the required behavior, relevant states and inputs. Derive cases from [acceptance conditions](../guides/requirements.md#acceptance-conditions-equivalence-partitioning-and-boundary-values) using equivalence partitioning and boundary value analysis. Vary one property at a time; keep others valid. Test applicable boundaries below, at and above their limits.
2. Review the scenarios as plain-language contracts, independently of test code, for clarity, correctness and sufficient, non-duplicated evidence. Agree on the scenarios before implementing them.
3. Implement each reviewed scenario in turn, keeping the Given, When and Then statements as its guide. Introduce fixtures, mocks and helpers only to support clear, reliable execution. Use meaningful Given / When / Then statements and follow [documenting code as a contract](../guides/documentation.md#document-code-as-a-contract).
4. Test through public interfaces at the simplest level that provides convincing evidence. Their [documented contracts](../guides/documentation.md#document-code-as-a-contract) state what each one guarantees. Organize unit tests by component contract; control collaborators and verify their cooperation separately with integration tests.
5. Give each test case a unique ID and link it to any relevant requirement IDs.
6. Implement automated tests using pytest for the backend and [Vitest or Playwright](#frontend-test-metadata) for the frontend. Mark each test with its requirement IDs, or `None` when no requirement applies.
7. Execute tests and report actual results. Do not change expected behavior simply to make a failing test pass.

## Test case format

**Test ID:** `TC-<requirement>-<NNN>`: three digits, numbered from 001 in the order of the requirement's acceptance rows, e.g. `TC-VOICE-005-001`. A test without a requirement uses its area, e.g. `TC-HEALTH-001` or `TC-MEDIA-001`.

**Requirements:** Relevant requirement IDs, or `None` with a short explanation when no requirement applies

**Title:** Behavior being verified

**Scenario:**

- **Given** — Initial conditions and system state
- **When** — Action or input
- **Then** — Expected observable result

Use this format for every test, including infrastructure and smoke tests without
requirement IDs. In automated tests:

- Store requirement links in `@pytest.mark.requirement(...)`.
- Store the test ID in `@pytest.mark.id("TC-...")`, not in the docstring.
- Write requirement markers first, followed by the test ID marker. Apply the same
  order when listing markers on parametrized cases.
- Express the title through a descriptive test name and an optional short docstring.
- Write complete `# Given …`, `# When …`, and `# Then …` statements beside their code;
  bare section labels are not scenarios.
- For parametrized tests, assign each case its own marker using
  `pytest.param(..., marks=pytest.mark.id("TC-..."), id="TC-...")`. The marker stores
  the traceability ID; the `id` argument makes it visible in pytest's case name.

Register the custom `requirement` and `id` markers in `pyproject.toml`. Keep
metadata in markers rather than repeating it in docstrings.

Do not invent requirement IDs or link unrelated requirements to a test. A missing
requirement ID does not remove the need for a test ID, title, or Given / When / Then
scenario.

## Example — Sajelly Notebook Import

**Test ID:** TC-IMG-007-001

**Requirement:** IMG-007

**Title:** Persist corrected text

- **Given** a notebook image has been processed and the reviewer has corrected the proposed text.
- **When** the reviewer approves and submits the corrected text.
- **Then** Sajelly saves exactly the approved text, linked to its source image, and the saved text can be retrieved unchanged.

## Pytest metadata and executable scenarios

Use pytest custom markers for identity and requirement linking. For example, an
infrastructure smoke test without an applicable requirement:

```python
import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.mark.requirement(None)
@pytest.mark.id("TC-HEALTH-001")
def test_health() -> None:
    """Infrastructure smoke test: report process liveness."""
    # Given the Sajelly application is running
    with TestClient(app) as client:
        # When a client requests the health endpoint
        response = client.get("/api/health")

    # Then it reports a healthy process as JSON
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"status": "ok"}
```

For an applicable requirement, use its ID, for example
`@pytest.mark.requirement("IMG-007")`. A test covering multiple requirements may
use multiple requirement markers.

When no requirement applies, use `@pytest.mark.requirement(None)`. A short docstring
can explain the test's purpose, such as an infrastructure smoke test. Use Python's
`None`, not the string `"None"`; it records the absence of a requirement link.

Keep test names descriptive and requirement IDs consistent with `system_requirements.md`.

Pytest markers provide links as metadata; they do not automatically verify requirement coverage or generate a traceability report.

## Frontend test metadata

Vitest and Playwright have no custom markers. Each test name therefore starts
with the test ID, followed by the requirement IDs in brackets and then the title:

```ts
it("TC-VOICE-005-015 [VOICE-005] pause keeps the audio and resume continues it", async () => {
  // Given …
  // When …
  // Then …
});
```

Write `[None]` when no requirement applies. Before a scenario is executable,
declare it with `it.todo(name)` or `test.fixme(name, () => {})` using the same
name, and keep its Given / When / Then comments.

## Verification and evidence

Maintain lightweight traceability:

**Requirement → Test Case → Executable Test → Execution Result**

For tests without a requirement ID, start the trace at the test case.

Link tests and requirements in both directions. Each test names its requirement
IDs, and each covered acceptance criterion in its owning file under
`docs/requirements/` lists its test cases in the Verification column of its
table, using test IDs, links and test levels only. Change only that column,
never the scenario or the criterion; the System Analyst reviews the change.

Record which tests ran, their results, and any failures or unverified behavior.
During [Realization](../workflow/realization/README.md#4-verification-report-tester),
the Tester writes this record as each capability's verification report, the
last commit of its realization PR.

**Done:** Tests follow the test case format and provide reproducible evidence for
the intended behavior and any linked requirements, or clearly identify what
remains unverified.

## Questions and collaboration

When important information is unclear, missing, or conflicting, first check the relevant authoritative sources. Follow the [Engineering Questions Guide](../guides/engineering_questions.md) to ask the role that owns the decision. Answer questions within this role's authority by referencing existing decisions or updating the authoritative artifact when needed. Keep the questions table for collaboration, not as a source of truth.
