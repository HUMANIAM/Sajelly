# Repository owner — Notebook Import

Status: future implementation brief. Runtime modules are proposed; the linked
Sajelly design contracts already exist.

- **Scope/files:** `AuthRepository`, `ImportRepository`, `LedgerRepository` and
  related persistence modules under `Sajelly/backend/src/sajelly/`.
  Proposed files: `auth/repo.py`, `notebook_import/repo.py`, `ledger/repo.py`.
- **Inspect first:** Sajelly's [auth repository protocol](../../../../backend/src/notebook_import_design/foundation.py),
  [import repository protocol](../../../../backend/src/notebook_import_design/extraction.py),
  and [ledger repository protocol](../../../../backend/src/notebook_import_design/confirmation.py).
  These declarations are contracts; SQL repository implementations do not exist yet.
- **Local guidance:** implement commit/rollback and persistence error handling
  within Sajelly, preserving the caller-owned PostgreSQL transaction contract.
- **Dependencies:** approved models/DTOs and service transaction/lock contract.
- **Acceptance:** support caller-owned transactions, explicit create/update data,
  current-version reads, candidate-before-customer row locking, uniqueness-based
  replay lookup and durable source/decision/history queries. No hidden commits or
  invented mandatory business defaults; permission/financial decisions stay in service.
- **Non-goals:** HTTP responses, provider/client state, customer choice and payment rules.
- **DoD/self-verification:** [matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md) PostgreSQL tests
  use separate connections for concurrent same-candidate and same-customer writes;
  prove rollback, lock ordering, unique replay and restart behavior. Record
  requirement/test links and layer review before service handoff.
