# EPIC-001 — Notebook Import tasks

Status: Phase 2 design proposal. `TASK-001` is submitted in
[PR #11](https://github.com/HUMANIAM/Sajelly/commit/5ac39a781718971a62048c656e3a4e76cdeefd81); the engineer directed
continuation and approved the minimal foundation and reviewer confirmation.
`TASK-002` remains partial on sample-dependent readiness;
`TASK-003` is submitted in [design PR #12](https://github.com/HUMANIAM/Sajelly/commit/83597cb7e0a47cb8718de3aa46b86a68afd923dd).
No runtime task is implemented.
`EPIC-001` preserves the legacy epic
alias `EP-05`; feature IDs identify the decomposition, not new requirements.

Sources: [epic](README.md), [requirements](../../../docs/requirements/system_requirements.md),
[architecture](../../../docs/architecture/README.md), and the existing
[task template](../../templates/task.md). PR slots refer to the
[execution plan](TASK-001-plan-notebook-import/execution-plan.md),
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

The [human decisions](TASK-002-resolve-import-readiness/decisions.md)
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

[Task index](README.md#tasks)
