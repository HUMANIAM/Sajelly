# Service owner — Notebook Import

Status: future implementation brief. Runtime modules are proposed; the linked
Sajelly design contracts already exist.

- **Scope/files:** `AuthService`, `ImportService`, `ReviewService`, `LedgerService`,
  `ImageStorage` and `ImageAdapter` boundary under `Sajelly/backend/src/sajelly/`.
  Proposed files: `auth/service.py`, `notebook_import/service.py`,
  `notebook_import/review_service.py`, `notebook_import/image_adapter.py`,
  `ledger/service.py`, `platform/image_storage.py`.
- **Inspect first:** Sajelly's [auth service protocol](../../../../backend/src/notebook_import_design/foundation.py),
  [import/storage/adapter protocols](../../../../backend/src/notebook_import_design/extraction.py),
  and [review/ledger protocols](../../../../backend/src/notebook_import_design/confirmation.py),
  alongside the [confirmation design](../design-confirmation.md).
  Working service implementations do not exist yet.
- **Local guidance:** implement bounded validation, compensation, and
  service-owned transactions within Sajelly. Share small helpers through the
  responsibility that owns them.
- **Dependencies:** approved model/schema/repo contracts; provisioned-role foundation.
- **Acceptance:** provider output remains untrusted; current roles authorize each
  action. LedgerService owns candidate-before-customer locks and one atomic commit
  of exact reviewer decision, source-linked entry and final candidate state.
  Changed/rejected/stale state cannot authorize saving; exact replay verifies the
  stored snapshot. Customer resolution and current balance constrain each write.
- **Non-goals:** route parsing, raw SQL, notebook/provider guessing, spoken-flow implementation.
- **DoD/self-verification:** [matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md) negative-state,
  concurrency, payment-limit, compensation and lost-response tests pass; inspect
  decision inputs against mutation inputs; record class/test links and service review.
