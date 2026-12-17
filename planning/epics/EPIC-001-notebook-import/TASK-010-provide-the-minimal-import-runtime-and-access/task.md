# TASK-010 — Provide the minimal import runtime and access

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

- **Type / owner / PR:** feature; backend/frontend foundation owners; F1. Branch:
  `TASK-010-provide-import-runtime`.
- **Description:** Create the independent Sajelly application, separate database
  connection, setup/provisioning path, and real role/session authentication needed
  by import. This scope is now explicitly approved; no voice application is added.
- **Requirements:** `SYS-001`, `SYS-002`, `SYS-003`; `AD-01`, `AD-07`, `AD-09`.
- **Dependencies:** Reviewed `TASK-003` design; approved foundation scope;
  `DEP-001` acceptance obligations. It is a prerequisite of `TASK-011`/F2.
- **Acceptance criteria:** The app runs with a separate durable database; a
  provisioned account can sign in/out; missing/expired/revoked sessions and
  unauthorized roles are denied; unsafe cookie-authenticated requests require
  anti-CSRF protection. No default password, public notebook route, or auth bypass
  exists. Role changes are enforced by the next protected operation.
- **Definition of Done:** Requirement-labelled service/API/session/security tests
  and actual SQLite startup/persistence evidence pass; source/classes,
  task/commit/PR links and developer commands are recorded; independent review
  precedes human review and authorized merge. No physical Android result is
  claimed from desktop or compiler-only checks.

