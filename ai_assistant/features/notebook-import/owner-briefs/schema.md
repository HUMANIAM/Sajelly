# Schema owner — Notebook Import

Status: future implementation brief; all paths are proposed.

- **Scope/files:** auth, import and ledger DTO modules under
  `Sajelly/backend/src/sajelly/`; consume the reviewed design contract and
  [verification matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md).
  Proposed files: `auth/schema.py`, `notebook_import/schema.py`, `ledger/schema.py`.
- **Inspect first:** [shared validators](../../../../../backend/src/features/shared/api/validators.py)
  and [resource DTOs](../../../../../backend/src/features/resource/schema.py).
- **Reuse:** adapt proven normalization/validation patterns locally. Reuse one
  representation of money/version/identifiers across DTOs; no Academy runtime import.
- **Dependencies:** approved design and sample-independent normalized envelope;
  service/model agreement. Real sample/provider format is a later explicit gate.
- **Acceptance:** distinguish omitted, null and empty fields; extraction may be
  incomplete but confirmation requires a resolvable customer, valid type/amount,
  expected candidate version and explicit per-entry action. The server resolves
  the confirmed customer/snapshot from persisted state. Never silently default unknown
  names, types, dates or amounts; expose uncertainty and state conflicts clearly.
  Extraction results allow zero proposals with transport `ExtractionResult.uncertainty`
  mapped to persisted `ExtractionAttempt.result_uncertainty`, plus bounded sanitized
  `warnings`; ImportView/ExtractionView returns that
  persisted current-attempt evidence and safe failure outcome, never raw provider errors.
  Include expected extraction version and safe lease-expiry/retry/status distinctions;
  a ready result is not eligible for reset/re-extraction, even with zero candidates.
- **Non-goals:** database access, customer selection, permission or financial decisions.
- **DoD/self-verification:** future boundary tests prove valid and malformed DTOs,
  absent/empty/stale confirmation and money edge cases; schema and client DTOs
  agree; requirement/test links and independent schema review are recorded.
