# TASK-011 — Provide the minimal customer and ledger foundation

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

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
- **Definition of Done:** Requirement-labelled tests run against real SQLite
  for foundational constraints, exact balance/history, validation and lock behavior;
  actual source links and financial boundary contracts are recorded. Synthetic
  fixtures are labelled. P6 must later prove real concurrent-payment limits,
  confirmation rollback/replay and photo provenance before DEP-003 is complete;
  foundation test primitives alone cannot satisfy those integration obligations.
