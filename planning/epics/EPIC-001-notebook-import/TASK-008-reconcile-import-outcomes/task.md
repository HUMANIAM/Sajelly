# TASK-008 — Reconcile import outcomes

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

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

