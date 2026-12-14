# Model owner — Notebook Import

Status: future implementation brief. Runtime modules are proposed; the linked
Sajelly design contracts already exist.
Read the design contract and [verification matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md).

- **Scope/files:** `Sajelly/backend/src/sajelly/` persistence modules for
  auth (`User`, `UserRoleGrant`, `AuthSession`), import (`ImportPhoto`,
  `ExtractionAttempt`, `CandidateEntry`, `ReviewDecision`), and ledger
  (`Customer`, `LedgerEntry`).
  Proposed files: `auth/model.py`, `notebook_import/model.py`, `ledger/model.py`.
- **Inspect first:** Sajelly's [foundation](../../../../backend/src/notebook_import_design/foundation.py),
  [extraction](../../../../backend/src/notebook_import_design/extraction.py), and
  [confirmation](../../../../backend/src/notebook_import_design/confirmation.py)
  declarations and the [design entry point](../design.md).
  These are typed contracts; persistence mappings do not exist yet.
- **Local guidance:** implement the specified relationships, constraints, and
  persistence ownership in Sajelly. Keep auth, import, customer, and ledger
  responsibilities distinct.
- **Dependencies:** contributor-approved LLD and foundation slices; stable schema and
  repo agreement on candidate version and confirmation snapshot.
- **Acceptance:** foreign keys and uniqueness preserve source/actor/customer
  links; one ledger entry per candidate; unknown extracted fields remain nullable;
  committed review evidence and financial history cannot be overwritten by review.
  ExtractionAttempt stores unique photo/version, server lease token/deadline,
  timestamps, safe outcome, `result_uncertainty` and bounded sanitized `warnings`.
  Persist these with publication/failure status even for zero results; the photo's
  current extraction version selects that attempt, without duplicate mutable summaries.
- **Non-goals:** business-rule orchestration, request DTOs, provider formats, auth defaults.
- **DoD/self-verification:** future SQLite constraint/rollback/restart tests
  in the matrix pass; inspect defaults, deletion behavior and migrations; update
  class-to-definition and requirement/test links and obtain specialist review.
  F2 proves customer/history/locking foundations; real candidate-bound confirmation,
  provenance and replay constraints must be proved with import state in P6.
