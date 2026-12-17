# Notebook Import — independent design review

Reviewer: `planning_review`, independent of the design authors. Date: 2026-11-06.
Reviewed base: `47d5569213c56d791c9ce156a9fe421f32b72e13` (planning PR #11).
Reviewed design commit: `c742c8f949c2cd64eb13ead07e7899df9497fd09` on
`TASK-003-design-notebook-import`. The initial and corrective passes inspected
the uncommitted Phase 2 worktree, including new design/decision/verification
documents, class and sequence sources, layer briefs, and updated requirements,
feature state, tasks, and PR graph. A final committed-scope check confirmed that
all 26 files match that reviewed worktree; scoped whitespace checks pass. This
hash records the design-content revision, not contributor approval or a later handoff commit.

## Summary

Ready for contributor design review after the initial findings below were resolved
and independently rechecked. No blocking design-review findings remain in the
reviewed design revision. The design preserves one backend and a separate SQLite
database, the minimal approved foundation scope, and individually authorized
reviewer confirmation. Functional and nonfunctional requirements remain explicit.
This is not contributor design approval, implementation sign-off, or merge authorization.

This review cannot establish implementation readiness from code or runtime
evidence: no implementation or executable tests are part of the design PR.
Representative notebook photographs, concrete provider/evaluation evidence,
measured targets, and actual Android/SQLite behavior remain acceptance gates.

## Findings and closure

### DR-001 — Foundation acceptance depended on future import integration

Severity: medium. Initial locations: `tasks.md`, TASK-011 acceptance/DoD;
`execution-plan.md`, foundation dependencies and P3 stack parent.

The initial F2 slice required candidate-bound atomic confirmation/replay while
being a prerequisite of the slices that create candidates. DEP-003 was also
shown as a prerequisite of its own delivering foundation. This can make a small
foundation PR impossible to accept without silently absorbing later slices.

Resolution requested: independently test customer/history, exact money, validation,
and locking primitives in F2; require actual candidate/decision/photo/ledger
atomicity and replay in P6. Represent obligation fulfillment without a dependency
cycle and keep the graph and slice-parent table consistent.

Status: resolved. `tasks.md` now separates F2 primitives from P6 candidate-bound
acceptance; `execution-plan.md` matches F2 → P3 and removes self-fulfillment
prerequisites. `design.md` specifies staged schema/versioned migrations: no fake
import provenance or production writer in F2; P6 introduces real foreign keys,
unique references, and required-provenance checks. Final-schema diagrams are
labelled accordingly. The verification matrix allocates F2 versus P6 proof.

### DR-002 — Public DTO inventory did not describe the returned state

Severity: medium. Initial location: `design.md:59`, complete-public-schema claim,
and public HTTP route table.

The routes return source/status, versioned candidates, customer/history choices,
and committed/replayed outcomes, but the proposed complete inventory initially
named only login/session, provider proposals, edit, and confirmation DTOs.
Extraction/rejection inputs and response/error fields were not frozen. Frontend,
schema, service, and route owners could implement incompatible snapshots.

Resolution requested: explicit request/response names and fields, exact versions,
states, uncertainty, nullable/omitted/empty behavior, strict unexpected fields,
and ledger/replay outcome semantics, with consistent diagrams and owner briefs.

Status: resolved. `design.md` now inventories upload, paging, extraction,
edit/reject/confirm, candidate/source, customer/history, committed/replayed result,
session/CSRF, and safe error DTOs. Required-nullable versus omitted fields,
unexpected-field rejection, decimal-string transport, state/version semantics,
and authorization-scoped complete pagination are explicit. The class diagram is
honestly described as selected DTOs rather than a complete schema inventory.

### DR-003 — Extraction evidence and lease races needed complete allocation

Severity: medium. Initial locations: `design.md:96`, `ExtractionAttempt` fields;
`owner-briefs/model.md:7`; extraction rows in `design-verification.md`.

The provider result includes extraction-wide uncertainty, but the initial stored
attempt only named a safe outcome and timestamps. An empty successful candidate
set therefore lacked an explicit persistent home for warnings. The newly added
attempt model was absent from the model owner's scope, and lease takeover,
expired/late publication, and ready-result/re-extraction races lacked dedicated
verification allocation.

Resolution requested: persist bounded extraction-wide warnings/uncertainty,
return them with zero/partial results after restart, align the attempt class and
briefs, and allocate real transaction/concurrency regression scenarios. Include
unknown metadata-commit reconciliation so compensation cannot delete live evidence.

Status: resolved. `design.md`, `diagrams/classes.mmd`, model/schema briefs, and
`design-verification.md` align the attempt model, lease/evidence state, and
transport `ExtractionResult.uncertainty` → persisted
`ExtractionAttempt.result_uncertainty` mapping. Zero/partial-result evidence
persists with the current attempt. Dedicated proposed tests now cover expired
lease takeover, late publication, ready-result/reviewed-state reset rejection,
restart evidence, and known rollback versus unknown metadata-commit compensation.

### DR-004 — Current feature wording still exposed a resolved confirmation gate

Severity: low. Initial location: `FEAT-003-confirmed-ledger-import/README.md:14`.

The current feature requirements still described SAFE-001 applicability as an
open decision after the engineer approved reviewer-only import confirmation.
Update the feature to reference the resolved clarification while retaining design,
sample/provider, exact-state, and financial gates. Historical planning-review
reports may retain their original scope.

Status: resolved. The current FEAT-003 requirements/dependencies now link the
approved reviewer-only decision and preserve remaining sample/design gates.

## Adversarial review coverage

- Compared class responsibilities, DTO boundaries, persistence fields, sequences,
  state transitions, layer briefs, requirements and planned verification.
- Challenged missing/null/empty version and candidate details, wrong photo or
  customer association, stale corrections/rejections, changed details, duplicate
  confirmation and reviewer mismatch. Confirmation must consume current stored
  details and actual authorized reviewer action, not provider/UI snapshots.
- Inspected candidate-before-customer locking, balance recomputation after the
  customer lock, one atomic decision/ledger/state commit, unique candidate/decision
  constraints, rollback, and verified replay after a lost response.
- Inspected real provisioned-role sessions, current access checks, private source
  delivery, CSRF/origin controls, bounded uploads, confined storage, and no default
  credentials/bypass or public image-key access.
- Challenged known rollback versus uncertain commit compensation; provider calls
  outside database locks; versioned extraction attempts; retries and stale/late
  responses; and zero/partial extraction with source omission inspection.
- Checked that no diagram links pretend planned source definitions exist and
  actual implementation links/tests must be introduced with the implementing PR.

## Checks and limits

Initial and final read-only checks ran through `backend/.venv/bin/python`: all
local Markdown targets resolve, requirement references exist, the PR graph is
acyclic, future test labels are unique, and no class diagram code-definition
links are claimed. Scoped whitespace checks pass. Diagram text and relationships
were inspected; rendering and runtime behavior are not established by this review.

### Final documentation and diagram follow-up

Independently rechecked the final worktree additions: the generated class SVG,
source-owned preview, [design-validation.md](design-validation.md), active-review
and contribution pointers, and TASK-002/TASK-003 commit records. Local targets
resolve across 29 Markdown files; the source contains 24 planned classes and four
sequence blocks. Scoped whitespace checks pass. The SVG parses as XML and contains
no scripts, event-handler attributes, external-resource references, or hyperlinks
to absent definitions. Proposed source locations remain explicitly unimplemented.

The author reports actual Mermaid 11.17.2 and cached-Chromium parse/render success
for all six diagrams after correcting statement separators in sequence labels;
that execution is recorded in the validation evidence. This reviewing agent
checked the source, generated XML, documentation consistency, and reported limits,
and does not claim to have independently run that browser rendering.

No new blocker was found for contributor design review. Commit/publication links must
still identify the actual resulting revision. Numeric extraction/latency acceptance,
real-photo/provider evidence, implementation, runtime verification, contributor design
approval, and merge authorization remain pending; diagram rendering does not
satisfy any of those gates.

No class, HTTP endpoint, database schema, source path, test, provider accuracy,
Android flow, or successful concurrency execution is claimed as implemented.
Contributor design approval, subsequent agent/layer reviews, actual test evidence,
acceptance gates, and contributor-authorized merges remain separate obligations.
