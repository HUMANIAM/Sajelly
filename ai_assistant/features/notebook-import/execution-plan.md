# Notebook Import execution and PR dependency plan

Status: proposed Phase 1 delivery sequence. Only P1 is being prepared now.
See [task definitions](../../../product-backlog/epics/EPIC-001-notebook-import/tasks.md)
for acceptance criteria and DoD, and the [epic](../../../product-backlog/epics/EPIC-001-notebook-import/README.md)
for the intended user outcome.

## PR dependency graph

`P1`–`P8` are local planning slot IDs; P1 is now GitHub PR #11, while P2–P8
remain unassigned. `B0` is the existing Sajelly import PR. Solid arrows show
intended stack parents; dotted arrows show
additional acceptance or external prerequisites. A graph edge grants no approval.

```mermaid
flowchart TD
  B0["B0: Sajelly baseline PR #10"] --> P1["P1: TASK-001 feature plan PR #11"]
  P1 --> P2["P2: TASK-002 readiness decisions + TASK-003 LLD"]
  P2 --> P3["P3: TASK-004 photo submission"]
  P3 --> P4["P4: TASK-005 candidate extraction"]
  P4 --> P5["P5: TASK-006 individual review"]
  P5 --> P6["P6: TASK-007 confirmed ledger import"]
  P6 --> P7["P7: TASK-008 recovery and reconciliation"]
  P7 --> P8["P8: TASK-009 E2E evidence and closure"]
  D1["DEP-001: runtime/access + first-release evidence"] -.-> P3
  D2["DEP-002: sample and confirmation agreement"] -.-> P2
  D3["DEP-003: customer and Ledger Service"] -.-> P6
  D1 -.-> D3
  P2 -.-> D3
  D1 -.-> P8
  D3 -.-> P8
```

`DEP-002` is resolved through `TASK-002` before P2 design is frozen; the graph
does not require a separate sample PR or create a cycle. `DEP-001`/`DEP-003`
represent separately approved delivery outside this import plan. Their missing
PR numbers are explicit blockers, not an assumption that the capabilities exist.

## Slices and review order

| Slot / tasks | Slice and vertical outcome | Stack parent / additional dependencies | Reviewer focus | Gate and current status |
| --- | --- | --- | --- | --- |
| B0 | Sajelly baseline: preserve supplied planning and scaffold | none | Imported sources and known scaffold gaps | [PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10), draft; unmerged at plan creation |
| P1 / TASK-001 | Feature planning: reviewable feature/task definitions and traceability | B0 | Requirement coverage, scope, missing prerequisites, thin PR boundaries | [PR #11](https://github.com/HUMANIAM/WebAcademy/pull/11), branch `TASK-001-plan-notebook-import`; initial agent review passed, human planning approval pending |
| P2 / TASK-002, TASK-003 | Import LLD: sample-informed contracts, class/sequence design, intended locations | P1 / DEP-002 owner decisions | Confirmation semantics, state ownership, component boundaries, failure sequences | Planned; do not begin before human planning approval; no implementation |
| P3 / TASK-004 | Contributor can submit a photo and a permitted reviewer retrieves its original | P2 / DEP-001, applicable DEP-002 limits/access decisions | Android take/choose/cancel, authorization, upload/storage compensation | Planned; implementation requires approved design and real runtime prerequisites |
| P4 / TASK-005 | Stored photos produce untrusted review candidates with uncertainty | P3 / sample/provider contract from DEP-002 | No fabrication or ledger writes, malformed/empty output, real sample evaluation | Planned; preserve source and honest extraction status |
| P5 / TASK-006 | Reviewer can compare, correct, accept/reject each candidate separately | P4 / approved confirmation contract | Source comparison, omissions, roles, stale/revised candidates, per-entry decisions | Planned; review state must not imply a ledger mutation |
| P6 / TASK-007 | Exactly confirmed valid entries enter the ledger once with photo evidence | P5 / DEP-003 | Current authorization, financial/customer rules, transaction/replay/concurrency invariants | Planned; real Ledger Service prerequisite must be met |
| P7 / TASK-008 | Interrupted and partial imports reconcile to durable per-entry outcomes | P6 / DEP-003 replay/query evidence | Lost response after commit, restart, concurrent review, honest UI success | Planned; core duplicate prevention already ships in P6 |
| P8 / TASK-009 | Full photo-to-ledger path verified and delivery graph closed | P7 / all prerequisite and slice acceptance evidence | Requirement-labelled E2E, actual class links, independent QA, unresolved findings | Planned; whole feature remains incomplete until human-approved merges |

P3–P7 include their focused regression/integration tests and traceability changes.
P8 concentrates on cross-feature acceptance and evidence; it is not a substitute
for testing each earlier PR. Split a slice further only when its final design
shows an independently reviewable outcome; update this graph before implementation.

## V-model verification mapping

Apply the [contribution workflow](../../../docs/contribution/README.md) to each
slice. These are planned evidence levels, not existing tests or passing results.
Phase 2 assigns exact test and class/source locations after planning approval.

| Definition level | Matching verification level | Notebook Import coverage | Delivery |
| --- | --- | --- | --- |
| Product intent and system requirements | System acceptance | Android photo → individual review → confirmed ledger entry with source evidence; NI-V-001, NI-V-007, NI-V-009, NI-V-015 | TASK-009 / P8, using the completed real path |
| API, Image Adapter, import handling, and Ledger Service boundaries | Integration checks | Authorized delivery, provider/DB failures, current confirmation, concurrent saves, replay, restart; NI-V-002–004, NI-V-006–008, NI-V-010–013 | TASK-004–008 / P3–P7, with each affected slice |
| Submission, extraction, review, and reconciliation responsibilities | Component checks | Cancel/invalid upload, uncertainty, independent correction/rejection, stale UI, mixed outcomes; NI-V-001, NI-V-004–006, NI-V-011 | TASK-004–008 / P3–P7 |
| Future classes and interfaces | Unit checks | Deterministic validation, transformation, and decision behavior defined by the approved LLD; no class names or locations are claimed yet | TASK-003 plans; TASK-004–008 deliver with source changes |

Access/privacy, durability/provenance, usability, and sample-derived quality and
latency criteria apply at the relevant levels. Their owners and open decisions
remain in the [traceability matrix](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md),
not in newly invented thresholds. Tests must identify their requirement IDs and
planned scenario; passing lower-level checks cannot establish system acceptance.

## Human phase gates and publication

1. Submit P1 with independent agent review. Wait for human planning approval
   before Phase 2; do not merge it or its parent without human authorization.
2. After approval, resolve `TASK-002` decisions and submit P2 separately. Keep
   future class/source locations marked planned until the implementing PR creates
   them. Design must retain the existing single-backend and Ledger Service boundaries.
3. Begin P3–P7 only after human design approval and each stated runtime gate.
   Preserve notebook import as a later product slice; changing first-release order
   needs explicit product approval rather than an implementation assumption.
4. Every PR gets an independent agent review before human review. Include task
   ID, affected requirement IDs, actual parent and additional dependency PR links,
   rationale, impact, focused verification evidence, and changed-file comments.
   Reply explicitly to all substantive findings; no automated merge is authorized.
5. Monitor applicable CI to a passing outcome. If path filters schedule no checks,
   say so and provide the appropriate local evidence; never describe absent CI
   or a documentation check as runtime verification.
6. After authorized merges, retarget child PRs to the merged parent or `main`,
   reconcile their diffs, and replace slot/dependency placeholders with actual
   PR/evidence links. Keep resolved history so the graph remains auditable.

## Naming and traceability records

Use the task ID/name as branch identity, following the contribution guide's
task-bearing examples: current `TASK-001-plan-notebook-import`, then e.g.
`TASK-003-design-notebook-import`. P2's branch uses its primary design task and
its body/commits explicitly link `TASK-002` as well. No guide defines an additional
branch prefix, so this plan does not invent one.

Commit subjects use `<activity>(<component>): <short action>` (at most 72
characters), with a blank line and `Task: TASK-###-task-name` footer. Record exact
messages, staged scope, verification, and resulting hashes in
`Sajelly/ai_assistant/feature/pr_commits.md`. Inspection uses `git status`,
`git diff`, and `git diff --cached` before each commit.

Every implementation PR updates requirement↔test links, task↔commit↔PR records,
and architecture↔component mappings. When a class exists, replace its explicitly
planned location with a clickable repository link to its actual definition at
the reviewed revision; verify links and reverse mappings before P8 closes.

## Parallel work without changing review gates

Planning agents may independently audit requirements, dependencies, and task
quality, followed by one reconciliation/review. After design approval, independent
layer work can be parallelized only where the frozen contracts permit it and
file ownership is explicit. The graph and human gates still govern delivery;
concurrency does not waive functional, access, durability, recovery, or measured
nonfunctional acceptance requirements.
