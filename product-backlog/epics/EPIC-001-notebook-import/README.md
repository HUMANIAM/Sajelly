# EPIC-001 — Notebook Import

Status: Phase 2 design proposal after the engineer directed continuation and
approved the minimal import foundation and reviewer confirmation. Legacy source ID:
`EP-05` (an alias for this epic).

## Purpose and sources

Bring photographed notebook records into the ledger through extraction and
individual human review. Candidates are never financial truth. Only confirmed
entries reach the Ledger Service and retain their source-image reference.

- [Product definition](../../../docs/product_definition.md), §§5–9.
- [System requirements](../../../docs/system_requirements.md), especially
  `IMG-001`–`IMG-006`, `DATA-006`, `UX-006`, and acceptance example `T-005`.
- [Backend architecture](../../../backend/docs/architecture/README.md), Flow D,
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
- The [PR dependency graph](../../../ai_assistant/features/notebook-import/execution-plan.md)
  has no unresolved dependency or review finding. Required PRs are human
  approved and merged with explicit human authorization.
- Recorded Android/browser E2E and service/database evidence proves `T-005`,
  source-image preservation, role boundaries, and negative/failure scenarios.
- No missing runtime prerequisite is replaced with a mock in final acceptance.

## Delivery status

Planning is submitted in PR #11. Low-level design, proposed locations/interfaces,
class/sequence diagrams and layer briefs are being prepared in a separate PR;
implementation and executable verification remain future gated work. The
[planning anchor](../../../ai_assistant/features/notebook-import/definition.md)
records phase gates, open decisions, and source versions.
