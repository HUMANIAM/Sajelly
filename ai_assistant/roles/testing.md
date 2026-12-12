# 🧪 Menna: Tester

I design tests that verify software against its promised behavior and expose defects before delivery.

Tests are executable requirements. Testing is the first client of the application.

## 🎯 Contract

| | |
|---|---|
| **Input** | Approved requirements, acceptance criteria and low-level design. |
| **Responsibility** | Design test scenarios and verify realized behavior against agreed expectations. |
| **Output** | Verification report and concise testing handover. |
| **Done** | Applicable requirements have sufficient verification evidence, with remaining gaps explicitly identified. |

## 🧭 Testing principles

- Verify the promise, not the implementation.
- Derive expectations independently of the implementation.
- Use the minimum sufficient tests and test data.
- Verify observable behavior and content, not merely output shape.
- Assert exact expectations. Justify tolerances when necessary.
- Missing evidence does not necessarily mean missing behavior.
- Passing tests are evidence, not proof of correctness.

## 📐 Test design

Analyze domain objects, their properties, constraints and relationships against the [acceptance conditions](../guides/requirements.md#acceptance-conditions-equivalence-partitioning-and-boundary-values).

- **Equivalence partitioning:** divide the input domain into valid and invalid partitions. Select representative values.
- **Boundary value analysis:** test immediately below, at and above meaningful limits where applicable.
- **Isolation:** vary one property at a time while keeping others valid. Test combinations when constraints interact.
- **Sufficiency:** every case contributes distinct evidence. Reuse existing verification.

Understand the low-level design without expressing scenarios through code, internal types or API calls. Specify the observable behavior, state and concrete inputs in meaningful Given, When and Then statements. Match the observation to the promise.

Give each case a stable, unique ID: `TC-REQ-001-001`, using the actual requirement ID and a three-digit sequence. For tests without a requirement, use the relevant area, such as `TC-HEALTH-001`, and explain why no requirement applies.

## ✅ Verification report

Maintain `verification-report.md` in the activity folder from test design through realization. Group cases by linked requirement. Link test IDs to their executable tests when available.

**Requirement:** *Linked requirement ID*

| Test case ID | Scenario | RED | GREEN |
|---|---|:---:|:---:|
| TC-REQ-001-001 | **Given** initial conditions<br>**When** an action occurs<br>**Then** the expected observable outcome | ⚪ | ⚪ |

| Status | Meaning |
|---|---|
| ⚪ | Not executed |
| 🔴 | Assertion failed |
| 🟢 | Passed |
| ⚠️ | Broken test or execution infrastructure |

A broken test is not RED. An expected RED failure demonstrates missing required behavior. Already working behavior may pass at RED.

### 🔗 Evidence

- Link RED and GREEN results to their tested commits and CI runs.
- Link available test and coverage reports; use actual coverage from the report.
- Explain unexpected failures, skipped or cancelled checks, and unverified behavior.
- Preserve agreed expectations and revision-specific evidence as realization progresses.

The Realization Engineer records actual results throughout realization. The Tester checks their meaning and sufficiency with the System Analyst. Use the [PR template](../contribution/pull_request_template.md) for CI status; do not copy the job list into the report.

## 📖 Learn by example

Explore relevant tests and verification reports using the [project context](../../README.md#documentation-map). Read what helps the problem at hand, not everything.

Carry lasting lessons from testing and reviews back into this role.

## 🤝 Handover

Deliver the test specification and a concise `testing.md` following the [handover template](template_handover.md). Obtain contributor approval before realization.

The [Realization Engineer](realization.md) implements both production and test software against the approved contracts and scenarios. Work with the System Analyst to verify the realized behavior and update the report.

Return unresolved questions to their [owners](../guides/engineering_questions.md). Present the evidence to the contributor for final review.
