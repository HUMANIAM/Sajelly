# Model owner — Notebook Import

Status: future implementation brief; all paths/classes below are proposed.
Read the design contract and [verification matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md).

- **Scope/files:** `Sajelly/backend/src/sajelly/` persistence modules for
  auth (`User`, `UserRoleGrant`, `AuthSession`), import (`ImportPhoto`,
  `ExtractionAttempt`, `CandidateEntry`, `ReviewDecision`), and ledger
  (`Customer`, `LedgerEntry`).
  Proposed files: `auth/model.py`, `notebook_import/model.py`, `ledger/model.py`.
- **Inspect first:** [Academy auth models](../../../../../backend/src/features/auth/models.py),
  [customer identity example](../../../../../backend/src/features/auth/user/models.py).
- **Reuse:** adapt SQLModel relationship/constraint patterns locally; do not
  import Academy runtime, SSO tables, or learning-domain models into Sajelly.
- **Dependencies:** human-approved LLD and foundation slices; stable schema and
  repo agreement on candidate version and confirmation snapshot.
- **Acceptance:** foreign keys and uniqueness preserve source/actor/customer
  links; one ledger entry per candidate; unknown extracted fields remain nullable;
  committed review evidence and financial history cannot be overwritten by review.
  ExtractionAttempt stores unique photo/version, server lease token/deadline,
  timestamps, safe outcome, `result_uncertainty` and bounded sanitized `warnings`.
  Persist these with publication/failure status even for zero results; the photo's
  current extraction version selects that attempt, without duplicate mutable summaries.
- **Non-goals:** business-rule orchestration, request DTOs, provider formats, auth defaults.
- **DoD/self-verification:** future PostgreSQL constraint/rollback/restart tests
  in the matrix pass; inspect defaults, deletion behavior and migrations; update
  class-to-definition and requirement/test links and obtain specialist review.
  F2 proves customer/history/locking foundations; real candidate-bound confirmation,
  provenance and replay constraints must be proved with import state in P6.
