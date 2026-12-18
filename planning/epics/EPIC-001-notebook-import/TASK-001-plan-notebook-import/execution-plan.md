# Notebook Import execution and PR dependency plan

Status: Phase 2 design proposal. P1 is submitted; P2 begins with readiness in
[PR #12](https://github.com/HUMANIAM/Sajelly/commit/83597cb7e0a47cb8718de3aa46b86a68afd923dd) following
the engineer's instruction to implement and the [approved scope decisions](../TASK-002-resolve-import-readiness/decisions.md).
See [task definitions](../tasks.md)
for acceptance criteria and DoD, and the [epic](../README.md)
for the intended user outcome.

## Review the published PRs

The graph exists to help the engineer choose the next focused change to review,
understand its prerequisites, and see what decision is requested. Review from the
foundation upward; each PR's Files changed tab compares only with its direct parent.

The published PRs are registered in GitHub stack #13.
GitHub's native stack map provides navigation and current PR status. The review
order is **#10 → #11 → #12 → #14 → #15 → #16 → #17 → #18**; stack #13 is a stack identifier, not another PR.

| Order | PR | Review decision | Direct dependency |
| --- | --- | --- | --- |
| 1 | [#10 — Sajelly baseline](https://github.com/HUMANIAM/Sajelly/commit/46c745f25f27760d8ca3f81ac2973e680df12332) | Is the supplied product/requirements/architecture baseline represented accurately? | none; base `main` |
| 2 | [#11 — Feature plan](https://github.com/HUMANIAM/Sajelly/commit/5ac39a781718971a62048c656e3a4e76cdeefd81) | Are feature boundaries, acceptance criteria and the proposed delivery slices reviewable? | `Depends On: #10` |
| 3 | [#12 — Readiness decisions](https://github.com/HUMANIAM/Sajelly/commit/83597cb7e0a47cb8718de3aa46b86a68afd923dd) | Are minimal foundation scope and reviewer confirmation correctly reflected in the tasks and requirements? | `Depends On: #11` |
| 4 | [#14 — Identity and access](https://github.com/HUMANIAM/Sajelly/commit/fba8d42d613bbe724ff5294b1b93d1b23907960d) | Are identity/session authority contracts complete? | `Depends On: #12` |
| 5 | [#15 — Photo extraction](https://github.com/HUMANIAM/Sajelly/commit/b5c6bfd90424b1ee6b1422350ebbc4e28ef494cd) | Are original evidence and untrusted proposals separated? | `Depends On: #14` |
| 6 | [#16 — Review and confirmation](https://github.com/HUMANIAM/Sajelly/commit/d9a71410a6ea55f0ae60e79d18a0a3d519fd84fb) | Does exact reviewer authorization reach one ledger transaction? | `Depends On: #15` |
| 7 | [#17 — Verification handoff](https://github.com/HUMANIAM/Sajelly/commit/81482da3aef32fbb50294c31f35eeb0a0bc07888) | Are requirements allocated to truthful future proof? | `Depends On: #16` |
| 8 | [#18 — Shared lessons](https://github.com/HUMANIAM/Sajelly/commit/68ca35a8ca27d906d151b3d51d1cfc142dfafd6a) | Will the next project discover these review conventions? | `Depends On: #17` |

Each PR description starts with its position, predecessor/successor links and
this compact review order. Keep the native stack, actual branch bases, and the
single `Depends On:` declaration consistent when adding or retargeting a PR.
Declaring `Depends On:` alone does not register a native GitHub stack. Adding a
stack or changing review navigation does not approve, merge, or implement a PR.

## Design review slices

The engineer found the original 42-file PR too difficult to review. P2 is now
six focused review decisions. Existing PR #12 retains its history and readiness
scope; component design and shared guidance move into dependent draft PRs.
No force push, merge or contributor approval is implied by this split.

| Slice | Outcome | Direct parent | Reviewer focus |
| --- | --- | --- | --- |
| D0 / PR #12 | Scope and confirmation readiness | PR #11 | Approved answers, task/requirement consequences, no new behavior |
| [#14](https://github.com/HUMANIAM/Sajelly/commit/fba8d42d613bbe724ff5294b1b93d1b23907960d) /  identity and access | Typed identity/session contracts and access design | D0 | Current actor, explicit roles, private-resource authority |
| [#15](https://github.com/HUMANIAM/Sajelly/commit/b5c6bfd90424b1ee6b1422350ebbc4e28ef494cd) /  photo extraction | Typed source/candidate/adapter contracts and intake sequences | D1 | Original evidence, unknown values, leased publication and retry |
| [#16](https://github.com/HUMANIAM/Sajelly/commit/d9a71410a6ea55f0ae60e79d18a0a3d519fd84fb) /  review and ledger confirmation | Typed edit/confirm/ledger contracts and financial sequences | D2 | Exact version, candidate-before-customer lock order, atomic result and replay |
| [#17](https://github.com/HUMANIAM/Sajelly/commit/81482da3aef32fbb50294c31f35eeb0a0bc07888) /  verification handoff | Requirement-test allocation, integrated overview and review evidence | D3 | Coverage and remaining real-runtime acceptance obligations |
| [#18](https://github.com/HUMANIAM/Sajelly/commit/68ca35a8ca27d906d151b3d51d1cfc142dfafd6a) /  engineering memory | Shared design guidance and concrete review lessons | D4 | Discoverable reuse across repository projects |

D1–D5 are published as PRs #14–#18, each based on its direct parent.
Published PR bodies and GitHub's native stack carry the same review order. F1 implementation begins only after the component design and
verification slices have received contributor design review. D5 adds no runtime gate.

## Planned implementation dependency graph

`P1`–`P8` and `F1`–`F2` are local planning slots. P1 is PR #11 and P2 is the design stack starting at PR #12; later
PR numbers are recorded when submitted. `B0` is the existing Sajelly import PR. Solid arrows show
intended stack parents; dotted arrows show
additional acceptance or external prerequisites. A graph edge grants no approval.

```mermaid
flowchart TD
  B0["B0: Sajelly baseline PR #10"] --> P1["P1: TASK-001 feature plan PR #11"]
  P1 --> P2["P2: readiness + focused design stack"]
  P2 --> F1["F1: TASK-010 minimal runtime and access"]
  F1 --> F2["F2: TASK-011 customer and ledger foundation"]
  F2 --> P3["P3: TASK-004 photo submission"]
  P3 --> P4["P4: TASK-005 candidate extraction"]
  P4 --> P5["P5: TASK-006 individual review"]
  P5 --> P6["P6: TASK-007 confirmed ledger import"]
  P6 --> P7["P7: TASK-008 recovery and reconciliation"]
  P7 --> P8["P8: TASK-009 E2E evidence and closure"]
  D2["DEP-002: real samples and provider acceptance"] -.-> P4
  F2 -.-> P6
  D2 -.-> P8
```

The engineer has approved delivering the minimal `DEP-001`/`DEP-003` capabilities
inside this stack as F1/F2. They remain real acceptance obligations until those
PRs deliver working code and tests. The graph does not imply those capabilities
already exist. DEP-001/DEP-003 are delivered and evidenced through F1/F2 rather
than represented as unknown external PRs. `DEP-002` remains the sample/provider acceptance gate: provisional
internal design is distinguishable from a sample-validated extraction contract.
The first read-only release is not redefined or automatically enabled by import work.

## Slices and review order

| Slot / tasks | Slice and vertical outcome | Stack parent / additional dependencies | Reviewer focus | Gate and current status |
| --- | --- | --- | --- | --- |
| B0 | Sajelly baseline: preserve supplied planning and scaffold | none | Imported sources and known scaffold gaps | [PR #10](https://github.com/HUMANIAM/Sajelly/commit/46c745f25f27760d8ca3f81ac2973e680df12332), draft; unmerged at plan creation |
| P1 / TASK-001 | Feature planning: reviewable feature/task definitions and traceability | B0 | Requirement coverage, scope, missing prerequisites, thin PR boundaries | [PR #11](https://github.com/HUMANIAM/Sajelly/commit/5ac39a781718971a62048c656e3a4e76cdeefd81); engineer directed continuation in chat; PR remains unmerged |
| P2 / TASK-002, TASK-003 | Import LLD: approved confirmation/scope, proposed classes/interfaces and sequences | P1 / recorded contributor decisions | Exact-state authorization, transaction/concurrency and sample-dependent boundaries | PR #12 readiness, followed by D1–D4 design/verification slices; contributor design review precedes runtime code |
| F1 / TASK-010 | Independent app starts against a separate database; provisioned roles can sign in | P2 / DEP-001 acceptance | No default credentials/bypass, sessions/CSRF, role revocation, private data, runnable setup | Approved scope; code not started |
| F2 / TASK-011 | Customer identities, exact ledger/history and locking primitives are available for import integration | F1 / approved ledger design | Exact money, explicit identity, history/validation and SQLite locks | Approved scope; full candidate-bound DEP-003 acceptance remains P6 |
| P3 / TASK-004 | Contributor can submit a photo and a permitted reviewer retrieves its original | F2 / DEP-001, applicable DEP-002 limits/access decisions | Android take/choose/cancel, authorization, upload/storage compensation | Planned; implementation requires approved design and real runtime prerequisites |
| P4 / TASK-005 | Stored photos produce untrusted review candidates with uncertainty | P3 / sample/provider contract from DEP-002 | No fabrication or ledger writes, malformed/empty output, real sample evaluation | Planned; preserve source and honest extraction status |
| P5 / TASK-006 | Reviewer can compare, correct, accept/reject each candidate separately | P4 / approved confirmation contract | Source comparison, omissions, roles, stale/revised candidates, per-entry decisions | Planned; review state must not imply a ledger mutation |
| P6 / TASK-007 | Exactly confirmed valid entries enter the ledger once with photo evidence | P5 / DEP-003 | Current authorization, financial/customer rules, transaction/replay/concurrency invariants | Planned; real Ledger Service prerequisite must be met |
| P7 / TASK-008 | Interrupted and partial imports reconcile to durable per-entry outcomes | P6 / DEP-003 replay/query evidence | Lost response after commit, restart, concurrent review, honest UI success | Planned; core duplicate prevention already ships in P6 |
| P8 / TASK-009 | Full photo-to-ledger path verified and delivery graph closed | P7 / all prerequisite and slice acceptance evidence | Requirement-labelled E2E, actual class links, independent QA, unresolved findings | Planned; whole feature remains incomplete until contributor-approved merges |

P3–P7 include their focused regression/integration tests and traceability changes.
P8 concentrates on cross-feature acceptance and evidence; it is not a substitute
for testing each earlier PR. Split a slice further only when its final design
shows an independently reviewable outcome; update this graph before implementation.

## V-model verification mapping

Apply the [contribution workflow](https://github.com/HUMANIAM/Zorba/blob/main/guides/README.md) to each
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
remain in the [traceability matrix](../traceability.md),
not in newly invented thresholds. Tests must identify their requirement IDs and
planned scenario; passing lower-level checks cannot establish system acceptance.

## Contributor phase gates and publication

1. P1 received independent agent review. The engineer has directed continuation
   and approved minimal foundation scope and reviewer confirmation in chat;
   neither P1 nor its parent may be merged without contributor authorization.
2. Record the `TASK-002` decisions and submit P2 separately. Keep
   future class/source locations marked planned until the implementing PR creates
   them. Design must retain the existing single-backend and Ledger Service boundaries.
3. Begin F1/F2 and P3–P7 only after contributor design review and each stated runtime gate.
   Preserve notebook import as a later product slice; changing first-release order
   needs explicit product approval rather than an implementation assumption.
4. Every PR gets an independent agent review before contributor review. Include task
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
characters), with a blank line and `Task: TASK-###-task-name` footer. Git history
preserves the exact messages, committed scope, and resulting hashes. Record
verification with the changeset. Inspect `git status`, `git diff`, and
`git diff --cached` before each commit.

Every implementation PR updates requirement↔test links, task↔commit↔PR records,
and architecture↔component mappings. When a class exists, replace its explicitly
planned location with a clickable repository link to its actual definition at
the reviewed revision; verify links and reverse mappings before P8 closes.

## Parallel work without changing review gates

Planning agents may independently audit requirements, dependencies, and task
quality, followed by one reconciliation/review. After design approval, independent
layer work can be parallelized only where the frozen contracts permit it and
file ownership is explicit. The graph and contributor gates still govern delivery;
concurrency does not waive functional, access, durability, recovery, or measured
nonfunctional acceptance requirements.
