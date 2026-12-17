## ✅ Verification report

Maintain the verification report in the project’s registered workspace from test design through realization, using its chosen template. The format below is a default. Group cases by linked requirement. Link test IDs to their executable tests when available.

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

The Realization Engineer records actual results throughout realization. The Tester checks their meaning and sufficiency with the System Analyst. Keep CI job lists out of the verification report.
