# Realization: Zorba Workflow Protocol

Zorba coordinates the [Designer](../../roles/design.md), [Tester](../../roles/testing.md), [Realization Engineer](../../roles/realization.md) and System Analyst. The contributor reviews and authorizes each handover.

[Realization sequence (PlantUML)](realization-sequence.puml)

## Start from agreed inputs

Start with the approved intent, relevant requirements, architecture, low-level design and test specification. Reuse existing approved artifacts rather than repeating planning. If a necessary decision is missing, return it to its [owner](../../guides/engineering_questions.md).

## Independent paths, then integration

Backend and frontend proceed independently against their agreed contract. The frontend may verify against a mock. When both paths are GREEN, an integration PR connects them using the same realization workflow: demonstrate RED against the real boundary, then GREEN after connecting the components. Return contract mismatches to the Designer, or to the Architect when subsystem boundaries change.

<a id="pr-1--low-level-design-designer"></a>

## Design before code

- **Production design:** the Designer delivers a documentation-only low-level design.
- **Test design:** the Tester delivers the test specification in `verification-report.md` and a concise `testing.md` handover.

Review, approve and merge each needed design before realizing it. Existing approved designs need no new PR.

## Realization: one capability per PR

Realize one coherent capability at a time. Include only its contracts, executable tests, implementation, requirement verification links and evidence. Keep existing working behavior intact.

### 1. RED (Realization Engineer)

Realize callable production interfaces and documented contracts, then turn the agreed scenarios into executable tests. Collaborate with the Designer and Tester if a contract or expectation is unclear.

Build, collect and execute the tests. New behavior fails for the expected reason; already working behavior and unaffected tests pass. A broken test is not meaningful RED.

Maintain requirement-to-test traceability using the [test metadata conventions](../../roles/realization.md#test-metadata). Push RED separately and update the verification report with actual results and evidence.

### 2. GREEN (Realization Engineer)

Realize the minimum behavior satisfying the unchanged tests and contracts. Add technical tests for implementation-specific invariants when needed. Return necessary changes to requirements, designs or expectations to their owners.

Run the affected tests and quality gates. Push GREEN separately and update the verification report with results for the tested revision.

### 3. Verification (Tester and System Analyst)

Review the realized test cases, requirement links and execution evidence against the agreed specification. Confirm RED failures are meaningful, GREEN results are sufficient and any gaps remain explicit. Update the report and present the capability PR to the contributor.

## Finish with evidence

Follow the [Tester role](../../roles/testing.md#-verification-report) for the report format and [quality gates](../../guides/quality_gates.md) for execution evidence. Use the activity's `verification-report.md`; for independent frontend work use `frontend-verification-report.md`. Existing capability-specific historical reports remain valid for their recorded revisions.

The contributor accepts and merges the contribution or returns findings. Self-review is not independent approval.
