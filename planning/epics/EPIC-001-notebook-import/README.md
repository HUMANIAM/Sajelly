# EPIC-001 — Notebook Import

[Epics](../README.md) · [Intent](intent.md) · [Shared checks](tasks.md)

## Tasks

- [TASK-001 · Plan Notebook Import](TASK-001-plan-notebook-import/task.md)
- [TASK-002 · Resolve import readiness](TASK-002-resolve-import-readiness/task.md)
- [TASK-003 · Design Notebook Import](TASK-003-design-notebook-import/task.md)
- [TASK-004 · Submit notebook photo](TASK-004-submit-notebook-photo/task.md)
- [TASK-005 · Extract import candidates](TASK-005-extract-import-candidates/task.md)
- [TASK-006 · Review import entries](TASK-006-review-import-entries/task.md)
- [TASK-007 · Save confirmed import](TASK-007-save-confirmed-import/task.md)
- [TASK-008 · Reconcile import outcomes](TASK-008-reconcile-import-outcomes/task.md)
- [TASK-009 · Verify Notebook Import end to end](TASK-009-verify-notebook-import-end-to-end/task.md)
- [TASK-010 · Provide the minimal import runtime and access](TASK-010-provide-the-minimal-import-runtime-and-access/task.md)
- [TASK-011 · Provide the minimal customer and ledger foundation](TASK-011-provide-the-minimal-customer-and-ledger-foundation/task.md)

Status: Phase 2 design proposal after the engineer directed continuation and
approved the minimal import foundation and reviewer confirmation. Legacy source ID:
`EP-05` (an alias for this epic).

## Purpose and sources

Bring photographed notebook records into the ledger through extraction and
individual human review. Candidates are never financial truth. Only confirmed
entries reach the Ledger Service and retain their source-image reference.

- [Product definition](../../../docs/product_definition.md), §§5–9.
- [System requirements](../../../docs/requirements/system_requirements.md), especially
  `IMG-001`–`IMG-006`, `DATA-006`, `UX-006`, and acceptance example `T-005`.
- [Backend architecture](../../../docs/architecture/README.md), Flow D,
  component responsibilities, and `AD-04`, `AD-07`–`AD-09`.
- [Original workflow reference](features/FEAT-001-photo-extraction/notebook-image-import-workflow.png).

The supplied documents are the baseline for this task. Their status labels are
unchanged; this plan does not grant new product or architecture approval.
Notebook import remains a later slice after the first read-only release.

## Feature decomposition

| ID and name | User outcome | Requirements | Dependencies |
| --- | --- | --- | --- |
| [FEAT-001 — Photo submission and candidate extraction](features/FEAT-001-photo-extraction/README.md) | A submitted photo reaches review with untrusted candidates and visible uncertainty. | IMG-001, IMG-002, IMG-005, UX-006, SYS-003 | Approved plan/design; DEP-001; DEP-002 |
| [FEAT-002 — Individual entry review](features/FEAT-002-entry-review/README.md) | A reviewer compares, corrects, accepts, or rejects entries separately; an administrator can check omissions. | IMG-003, IMG-005, IMG-006, SYS-003 | FEAT-001; approved confirmation decision |
| [FEAT-003 — Confirmed ledger import and reconciliation](features/FEAT-003-confirmed-ledger-import/README.md) | Only confirmed entries change the ledger, once, with source evidence. | IMG-004, DATA-006; applicable FIN, DATA, CUS and SAFE safeguards | FEAT-002; DEP-003 |

## Epic acceptance criteria

1. Given an authorized contributor on Android, taking or choosing a photo sends
   it to an authorized reviewer through the small camera entry point; cancel or
   failed submission does not claim delivery.
2. Given readable, partial, unreadable, or empty extraction results, the reviewer
   can see the original photo, individual candidates, and uncertainty. No name,
   amount, or financial record is invented to make extraction appear successful.
3. Given several candidates, correcting and confirming one affects only that
   entry. Unreviewed, rejected, stale, or ambiguous candidates do not enter the ledger.
4. Given a confirmed valid entry, the Ledger Service saves it with a resolvable,
   authorized source-image reference. Repeating confirmation does not duplicate it.
5. Given an administrator comparing the page and proposals, omissions are
   inspectable. Automatic omission detection and manual missing-entry creation
   are not added without an agreed requirement.
6. Given provider, storage, authorization, network, or database failure, the
   interface reports the actual outcome and supports safe recovery. Financial
   success requires a durable ledger mutation or a verified replay of one.

## Definition of Done

- All features and [tasks](tasks.md) meet their acceptance criteria.
- [Traceability](traceability.md) connects requirements, tests, design classes,
  source definitions, tasks, commits, PRs, and architecture in both directions.
- The [PR dependency graph](TASK-001-plan-notebook-import/execution-plan.md)
  has no unresolved dependency or review finding. Required PRs are human
  approved and merged with explicit human authorization.
- Recorded Android/browser E2E and service/database evidence proves `T-005`,
  source-image preservation, role boundaries, and negative/failure scenarios.
- No missing runtime prerequisite is replaced with a mock in final acceptance.

## Delivery status

Planning is submitted in PR #11. Low-level design, proposed locations/interfaces,
class/sequence diagrams and layer briefs are being prepared in a separate PR;
implementation and executable verification remain future gated work. The
[planning anchor](TASK-001-plan-notebook-import/definition.md)
records phase gates, open decisions, and source versions.
