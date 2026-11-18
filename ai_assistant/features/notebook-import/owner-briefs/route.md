# Route owner — Notebook Import

Status: future implementation brief. Runtime modules are proposed; the linked
Sajelly design contracts already exist.

- **Scope/files:** FastAPI app wiring, auth dependencies and auth/import/ledger
  route modules under `Sajelly/backend/src/sajelly/` as assigned by the LLD.
  Proposed files: `app.py`, `auth/route.py`, `notebook_import/route.py`, `ledger/route.py`.
- **Inspect first:** the [foundation API contract](../design-foundation.md),
  [intake API contract](../design-intake.md), and
  [confirmation API contract](../design-confirmation.md).
  Working route and dependency examples do not exist yet in Sajelly.
- **Local guidance:** keep HTTP parsing, dependency wiring, and status mapping
  in thin routes. Use Sajelly's server-persisted opaque session and approved
  error envelope; obtain authorization from the current server-owned state.
- **Dependencies:** approved API/DTO/service contracts and runtime/auth foundation.
- **Acceptance:** authenticate protected requests, enforce approved origin/CSRF and
  cookie policy, parse uploads within bounds, map auth/validation/conflict/failure
  accurately, and deliver private images through authorized responses. Routes do
  not calculate balances, approve candidates, execute SQL or report early success.
- **Non-goals:** service decisions, public image hosting, fallback credentials/roles.
- **DoD/self-verification:** future direct-request integration tests in the
  [matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md) prove missing/expired/revoked sessions,
  role and image authorization, invalid payloads and stale conflicts. Include
  requirement/test links and independent route review.
