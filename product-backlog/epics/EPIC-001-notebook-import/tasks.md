# EPIC-001 — Notebook Import tasks

Status: Phase 2 design proposal. `TASK-001` is submitted in
[PR #11](https://github.com/HUMANIAM/WebAcademy/pull/11); the engineer directed
continuation and approved the minimal foundation and reviewer confirmation.
`TASK-002` remains partial on sample-dependent readiness;
`TASK-003` is submitted in [design PR #12](https://github.com/HUMANIAM/WebAcademy/pull/12).
No runtime task is implemented.
`EPIC-001` preserves the legacy epic
alias `EP-05`; feature IDs identify the decomposition, not new requirements.

Sources: [epic](README.md), [requirements](../../../docs/system_requirements.md),
[architecture](../../../backend/docs/architecture/README.md), and the existing
[task template](../../task_template.md). PR slots refer to the
[execution plan](../../../ai_assistant/features/notebook-import/execution-plan.md),
not assigned GitHub PR numbers. Owners are roles pending assignment.

## Shared completion rules

Every task below also requires its acceptance criteria to be met, its dependency
evidence to be linked, an initial independent agent review before human review,
all review findings to be answered, and human approval before merge. Commits and
the PR identify the task, affected requirement IDs, parents, and verification.
Implementation tasks include requirement-labelled regression tests in their own
PR; `TASK-009` adds the cross-feature end-to-end evidence, rather than postponing
all testing until the end. No tests, classes, or runtime behavior are claimed to
exist in Phase 1. A task is delivered only after its required PRs are approved and
merged, not when a draft is opened.

## Prerequisite acceptance obligations

The [human decisions](../../../ai_assistant/features/notebook-import/decisions.md)
now authorize the minimal runtime/access/customer/ledger foundation as
`TASK-010`/`TASK-011`, with their own PRs. No unrelated voice or accounting
subsystem is included. All prerequisites still require real delivery/evidence;
no mock satisfies final acceptance. Sample-dependent decisions remain open.

### DEP-001 — Sajelly runtime, access, and first-release readiness

- **Description / owner:** Platform and product owners provide a working Sajelly
  client/backend, durable storage, and authorized contributor/reviewer/admin
  access. Preserve the product's read-only first-release precedence.
- **Requirements:** `SYS-001`–`SYS-003`, `UX-006`; product §7 and requirements §12.
- **Dependencies:** Sajelly baseline PR #10; approved design and `TASK-010`/F1.
  First-release acceptance remains a release gate, not extra voice implementation.
- **Acceptance criteria:** Authorized roles can enter the application; other
  roles cannot retrieve business records/images or perform review mutations;
  persistence survives restart. Enabling the later import slice for release
  still requires recorded first-release acceptance or an explicit changed order.
- **Definition of Done:** Owners link approved/merged prerequisite PRs and real
  runtime/access evidence; `TASK-002` records compatibility and readiness. This
  plan alone does not satisfy this dependency.

### DEP-002 — Representative notebook samples and import acceptance contract

- **Description / owner:** Product owner, import reviewer, and ledger owner
  supply approved representative samples and settle the information actually
  present, supported entry types, uncertainty, review authorization, and targets.
- **Requirements:** `IMG-002`–`IMG-006`, `FIN-003`, `SAFE-001`–`SAFE-008` as applicable.
- **Dependencies:** Human approval of `TASK-001`; decisions are collected by
  `TASK-002`, then expressed in the `TASK-003` design.
- **Acceptance criteria:** Sample coverage includes readable, ambiguous, partial,
  and missed entries; expected outcomes are agreed without inventing names,
  amounts, dates, or prior transactions. The owner resolves how `IMG-004`
  reviewer confirmation relates to `SAFE-001` spoken confirmation and the
  architecture's confirmed-proposal boundary. Image retention/access, permitted
  upload types/size, provider timeout/recovery, and measurable extraction/latency
  acceptance targets have owners and decisions before relevant implementation.
- **Definition of Done:** Decisions and source/sample references are approved in
  P2; sensitive samples remain outside Git unless explicitly approved for sharing.
  No numerical SLA or confirmation interaction is invented by this plan.

### DEP-003 — Customer and Ledger Service readiness

- **Description / owner:** Ledger owner supplies real customer resolution,
  financial validation/history, confirmation evidence, and durable commit/replay
  capabilities that the import handler can call through the approved boundary.
- **Requirements:** `CUS-004`, `CUS-006`, `FIN-003`, `FIN-004`, `DATA-001`–`DATA-006`,
  `SAFE-002`–`SAFE-008`; `SAFE-001` applicability resolved in `TASK-002`.
- **Dependencies:** `DEP-001`; the P2 import agreement; approved minimal ledger
  delivery through `TASK-011`/F2. Actual source/evidence is still absent.
- **Acceptance criteria:** Ambiguous customers are not silently chosen/merged;
  an amount-owed-only record can become an opening balance; invalid financial
  changes are rejected; duplicate confirmation cannot insert twice; source-image
  and confirmation evidence remain traceable after restart.
- **Definition of Done:** Ledger owner links approved/merged source and test
  evidence for the actual service contract, including rollback/replay behavior.
  The engineer has approved the minimal import-specific foundation; a full
  conversational ledger or unrelated authentication product remains excluded.

## Task backlog

### TASK-001 — Plan Notebook Import

- **Type / owner / PR:** docs; feature lead; P1. Branch:
  `TASK-001-plan-notebook-import`.
- **Description:** Derive features, implementation tasks, acceptance criteria,
  dependencies, traceability obligations, and small PR slices from the existing epic.
- **Requirements:** `IMG-001`–`IMG-006`, `DATA-006`, `UX-006`, and applicable
  safeguards in [traceability](traceability.md).
- **Dependencies:** Baseline [PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10).
- **Acceptance criteria:** Each feature/task has an ID, description, acceptance
  criteria, DoD, and dependencies; the graph distinguishes real PRs from planned
  slots and external blockers; no design/code/test implementation is introduced.
- **Definition of Done:** Links, requirement references, task/graph consistency,
  and review findings are checked; the reviewed planning PR is submitted and
  then human approved/merged before Phase 2 begins.

### TASK-002 — Resolve import readiness

- **Type / owner / PR:** docs; product engineer with reviewer/ledger/platform
  owners; P2, before low-level design is frozen.
- **Description:** Inspect samples and record the unresolved decisions listed in
  `DEP-002`; confirm the evidence and delivery ownership for `DEP-001`/`DEP-003`.
- **Requirements:** `IMG-002`–`IMG-006`, `SYS-003`, `FIN-003`, `SAFE-001`–`SAFE-008`.
- **Dependencies:** Human-approved `TASK-001`; access to representative samples
  and the responsible product/ledger owners. Runtime prerequisites may remain
  explicitly blocked while their interfaces are agreed for design.
- **Acceptance criteria:** The sample-derived entry contract and confirmation
  interpretation have explicit owner decisions; entry types, limits, retention,
  accuracy/latency measurement, and provider failure/retry expectations are
  recorded; unavailable runtime/ledger evidence is listed as blocked, not ready.
- **Definition of Done:** Product/ledger owners approve the decision record; all
  design-critical questions are closed before `TASK-003` is approved. Broader
  prerequisite delivery remains separately authorized and visible in the graph.

### TASK-003 — Design Notebook Import

- **Type / owner / PR:** docs; feature lead and design/layer specialists; P2.
- **Description:** Produce the Phase 2 class/interface responsibilities,
  relationships, sequence diagrams, state/failure rules, and proposed source
  locations within the existing architecture.
- **Requirements:** All direct epic requirements and applicable safeguards.
- **Dependencies:** Human-approved `TASK-001`; `TASK-002` design-critical decisions.
- **Acceptance criteria:** Design maps every requirement and risky scenario to
  components/interfaces and intended verification; mutation uses current
  authorized state rather than stale UI or model output; upload, extraction,
  review, save, replay, and failure sequences preserve Ledger Service ownership.
- **Definition of Done:** Agent and human design review pass; diagrams label
  planned classes/locations as planned, with no links pretending absent code
  exists; owner briefs and verification matrix are frozen before implementation.

### TASK-004 — Submit notebook photo

- **Feature / type / owner / PR:** `FEAT-001`; feature; frontend/backend owners; P3.
- **Description:** Deliver the small camera entry point, take/choose/cancel
  behavior, authorized upload, durable original image, and reviewer delivery.
- **Requirements:** `UX-006`, `IMG-001`, `IMG-006`, `SYS-001`, `SYS-003`.
- **Dependencies:** Approved `TASK-003`; satisfied `DEP-001` and relevant `DEP-002`
  limits/access/retention decisions.
- **Acceptance criteria:** An Android contributor can take or choose a photo
  and the authorized reviewer can retrieve the original; cancellation and invalid
  uploads do not claim delivery; denied access, interrupted upload, and storage/DB
  failure leave no exposed orphan image and no financial change.
- **Definition of Done:** Requirement-labelled upload/access integration tests,
  Android camera/file-picker checks, and persistence/failure evidence pass;
  actual implemented classes and task/commit/PR links are recorded.

### TASK-005 — Extract import candidates

- **Feature / type / owner / PR:** `FEAT-001`; feature; import service/adapter owners; P4.
- **Description:** Use the Image Adapter to turn the stored image into proposed
  entries with source association and visible uncertainty, without ledger writes.
- **Requirements:** `IMG-002`, `IMG-005`, `IMG-006`, `DATA-006`, `SYS-003`.
- **Dependencies:** `TASK-004`; approved `DEP-002` sample/entry/provider agreement.
- **Acceptance criteria:** Readable information becomes unreviewed candidates;
  unreadable/missing fields and zero results stay visible without fabricated
  values; malformed/provider-timeout/retry outcomes are honest and recoverable;
  extracting again never confirms or saves financial entries.
- **Definition of Done:** Requirement-labelled adapter/service tests and a
  controlled real-provider sample evaluation meet the approved measured targets;
  source and uncertainty remain available for review; the ledger is unchanged.

### TASK-006 — Review import entries

- **Feature / type / owner / PR:** `FEAT-002`; feature; UI/import-service owners; P5.
- **Description:** Provide source comparison and individual correction,
  acceptance/rejection decisions outside the main voice screen.
- **Requirements:** `IMG-003`, `IMG-005`, `IMG-006`, `SYS-003`; confirmation rules
  approved in `TASK-002`.
- **Dependencies:** `TASK-005`; approved review/confirmation design in `TASK-003`.
- **Acceptance criteria:** Correcting or rejecting one candidate leaves the
  others unchanged; the administrator can inspect the full photo for omissions,
  including an empty extraction; incomplete/ambiguous entries cannot be confirmed;
  stale or changed details cannot reuse an earlier confirmation; unauthorized
  review and failed requests do not alter the displayed durable outcome falsely.
- **Definition of Done:** Requirement-labelled UI/service tests and Android/browser
  evidence cover correction, rejection, uncertainty, omissions, role boundaries,
  stale data, and interrupted requests. Review alone claims no ledger success.

### TASK-007 — Save confirmed import

- **Feature / type / owner / PR:** `FEAT-003`; feature; import/ledger owners; P6.
- **Description:** Pass one exactly confirmed candidate through the Ledger
  Service and preserve its original image and confirmation evidence.
- **Requirements:** `IMG-004`, `DATA-001`–`DATA-006`, `FIN-003`, `FIN-004`, `CUS-004`,
  `CUS-006`, `SAFE-002`–`SAFE-008`; `SAFE-001` as decided by the owners.
- **Dependencies:** `TASK-006`; satisfied `DEP-003`; approved confirmation contract.
- **Acceptance criteria:** Only the exact confirmed valid entry is saved with a
  durable authorized photo reference; unreviewed/rejected/changed/ambiguous
  entries save nothing; amount-owed-only input can become an opening balance;
  financial constraints remain ledger-owned; concurrent/replayed confirmation
  creates at most one financial entry; commit failure cannot report success.
- **Definition of Done:** Requirement-labelled real service/database tests prove
  entry, confirmation, photo, balance/history, rollback, and concurrency state;
  class diagrams link to actual definitions; no direct handler/client/model DB bypass.

### TASK-008 — Reconcile import outcomes

- **Feature / type / owner / PR:** `FEAT-003`; feature; UI/import/ledger owners; P7.
- **Description:** Show durable per-entry outcomes and recover interrupted or
  partially completed reviews without duplicate imports or lost source evidence.
- **Requirements:** `IMG-003`, `IMG-004`, `IMG-006`, `DATA-006`, `SAFE-005`–`SAFE-007`,
  `SYS-003`; persistence boundary `AD-07`.
- **Dependencies:** `TASK-007`; the real replay/query capabilities of `DEP-003`.
- **Acceptance criteria:** Lost response after commit is reconciled with stored
  results; restart/retry cannot import twice; mixed saved/pending/rejected/failed
  entries remain individually distinguishable; accepted detail changes require
  new authorization; source images remain retrievable only to permitted roles.
- **Definition of Done:** Requirement-labelled recovery/UI/database tests prove
  before-commit and after-commit failures, restart, concurrent reviewers, and safe
  replay; screenshots/logs correspond to the checked revision and actual state.

### TASK-009 — Verify Notebook Import end to end

- **Feature / type / owner / PR:** `FEAT-003` and epic; test; independent verifier
  and feature lead; P8.
- **Description:** Complete cross-feature verification and evidence/traceability
  for the actual deployed test path, including requirements example `T-005`.
- **Requirements:** `IMG-001`–`IMG-006`, `DATA-006`, `UX-006`, all applicable
  safeguards recorded in [traceability](traceability.md).
- **Dependencies:** `TASK-004`–`TASK-008`; satisfied `DEP-001`–`DEP-003`; approved
  sample expectations/targets and a real end-to-end test environment.
- **Acceptance criteria:** An Android photo reaches review; one corrected and
  confirmed entry alone reaches the ledger with its source; uncertainty, omission
  inspection, rejection, denied access, invalid finances, retries, provider/storage/
  DB failure, stale confirmation, and restart have evidence matching expectations.
- **Definition of Done:** Tests reference the requirement IDs they verify and
  evidence names the commit/environment/results; no mocked runtime/ledger stands
  in for final E2E; requirements↔tests, diagrams↔actual class links, tasks↔commits↔PRs,
  and architecture↔components are checked in both directions. Every required PR is
  agent reviewed, human approved, merged with authorization, and graph-resolved.

### TASK-010 — Provide the minimal import runtime and access

- **Type / owner / PR:** feature; backend/frontend foundation owners; F1. Branch:
  `TASK-010-provide-import-runtime`.
- **Description:** Create the independent Sajelly application, separate database
  connection, setup/provisioning path, and real role/session authentication needed
  by import. This scope is now explicitly approved; no voice application is added.
- **Requirements:** `SYS-001`, `SYS-002`, `SYS-003`; `AD-01`, `AD-07`, `AD-09`.
- **Dependencies:** Reviewed `TASK-003` design; approved foundation scope;
  `DEP-001` acceptance obligations. It is a prerequisite of `TASK-011`/F2.
- **Acceptance criteria:** The app runs with a separate durable database; a
  provisioned account can sign in/out; missing/expired/revoked sessions and
  unauthorized roles are denied; unsafe cookie-authenticated requests require
  anti-CSRF protection. No default password, public notebook route, or auth bypass
  exists. Role changes are enforced by the next protected operation.
- **Definition of Done:** Requirement-labelled service/API/session/security tests
  and actual PostgreSQL startup/persistence evidence pass; source/classes,
  task/commit/PR links and developer commands are recorded; independent review
  precedes human review and authorized merge. No physical Android result is
  claimed from desktop or compiler-only checks.

### TASK-011 — Provide the minimal customer and ledger foundation

- **Type / owner / PR:** feature; model/repo/service owners; F2. Branch:
  `TASK-011-provide-import-ledger`.
- **Description:** Supply explicit customer identities and a real ledger/history
  foundation for import, with exact financial arithmetic, append-only history
  queries, and customer-locking primitives. Candidate-bound confirmation,
  source provenance, and idempotent saving are integrated in `TASK-007`/P6.
- **Requirements:** `CUS-004`, `CUS-006`, `FIN-001`–`FIN-004`, `DATA-001`–`DATA-006`,
  `SAFE-002`–`SAFE-008`, `SYS-003`; `IMG-004` reviewer-confirmation clarification.
- **Dependencies:** `TASK-010`/F1 and reviewed `TASK-003`; `DEP-003` obligations.
  Real import-linked commit acceptance also requires the candidate/review slices
  `TASK-004`–`TASK-007`; a foundation PR alone does not satisfy all of `DEP-003`.
- **Acceptance criteria:** Distinct customers are never silently merged or chosen;
  history stores/queries retain exact opening-balance/purchase/payment values;
  balance calculation and validation reject invalid financial values; customer
  locking primitives serialize distinct database connections. No public write
  path, name-based identity selection, or normal history deletion is exposed.
  Actual candidate/decision integration and atomic confirmation are P6 criteria,
  not functionality claimed before the candidate slices exist.
- **Definition of Done:** Requirement-labelled tests run against real PostgreSQL
  for foundational constraints, exact balance/history, validation and lock behavior;
  actual source links and financial boundary contracts are recorded. Synthetic
  fixtures are labelled. P6 must later prove real concurrent-payment limits,
  confirmation rollback/replay and photo provenance before DEP-003 is complete;
  foundation test primitives alone cannot satisfy those integration obligations.
