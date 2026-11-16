# Repository owner — Notebook Import

Status: future implementation brief; all paths/classes are proposed.

- **Scope/files:** `AuthRepository`, `ImportRepository`, `LedgerRepository` and
  related persistence modules under `Sajelly/backend/src/sajelly/`.
  Proposed files: `auth/repo.py`, `notebook_import/repo.py`, `ledger/repo.py`.
- **Inspect first:** [SQL transaction helpers](../../../../../backend/src/features/shared/repo/sql_helpers.py)
  and [resource repository](../../../../../backend/src/features/resource/repo.py).
- **Reuse:** adapt commit/rollback/error mapping locally; Academy's SQLite-specific
  helpers are examples, not PostgreSQL-compatible dependencies to import blindly.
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
