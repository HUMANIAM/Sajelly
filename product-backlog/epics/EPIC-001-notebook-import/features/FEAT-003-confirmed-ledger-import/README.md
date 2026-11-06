# FEAT-003 — Confirmed ledger import and reconciliation

Parent: [EPIC-001](../../README.md). Status: planned, not implemented.

## Description

Pass only individually confirmed, valid entries to the Ledger Service and report
the durable outcome. Preserve the photo reference and financial history; handle
retries and partially completed reviews without duplicating financial records.

## Requirements and dependencies

Direct requirements: `IMG-004`, `DATA-006`.
Applicable safeguards: `DATA-001`–`DATA-005`, `FIN-003`, `FIN-004`, `CUS-004`,
`CUS-006`, `SAFE-002`–`SAFE-008`. The engineer approved explicit reviewer
confirmation without spoken confirmation for imports; see the
[decision record](../../../../../ai_assistant/features/notebook-import/decisions.md).
Dependencies: `FEAT-002`, `DEP-003` real customer/ledger capability, approved
confirmation semantics, sample-validated entry formats (`TASK-002`), and design review.
Architecture: Photo Import Handler → Ledger Service → Ledger Store; `AD-07`–`AD-09`.

## Acceptance criteria

1. Given one confirmed valid candidate, only its exact reviewed details are
   passed to the Ledger Service; its saved entry retains the original image.
2. Given unreviewed, rejected, incomplete, stale, or already-consumed confirmation,
   the system saves no new financial entry. A verified replay returns the earlier
   outcome without inserting a duplicate.
3. Given an old amount-owed-only record, it can become an opening balance without
   invented transactions; ambiguous customers and invalid financial changes are
   blocked by the Ledger Service under the approved contract.
4. Given database failure or a lost response after commit, the displayed result
   reconciles with durable state; a retry cannot create another entry.
5. Given several candidates and a failure on one, only durable confirmed outcomes
   are reported as imported; pending/rejected/failed entries stay distinguishable.
6. Given a saved import and a service restart, an authorized reviewer can still
   retrieve its source evidence, confirmation trace, and financial history.

## Definition of Done

`TASK-007`, `TASK-008`, and `TASK-009` are reviewed and merged. Requirement-labelled
tests verify database/image state, replay/concurrency, failure recovery, and
access. Real E2E evidence satisfies the epic and `T-005`; class diagrams link to
actual implemented definitions and bidirectional traceability is complete.
No mocked ledger or unchecked model assertion authorizes a production write.
