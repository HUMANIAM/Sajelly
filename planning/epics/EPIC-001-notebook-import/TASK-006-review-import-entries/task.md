# TASK-006 — Review import entries

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

- **Feature / type / owner / PR:** `FEAT-002`; feature; UI/import-service owners; P5.
- **Description:** Provide source comparison and individual correction,
  acceptance/rejection decisions outside the main voice screen.
- **Requirements:** `IMG-003`, `IMG-005`, `IMG-006`, `SYS-003`; confirmation rules
  approved in `TASK-002`.
- **Dependencies:** `TASK-005`; approved review/confirmation design in `TASK-003`.
- **Acceptance criteria:** Correcting or rejecting one candidate leaves the
  others unchanged; the administrator can inspect the full photo for omissions,
  including an empty extraction; incomplete/ambiguous entries cannot be confirmed;
  stale or changed details cannot reuse an earlier confirmation; unauthorized
  review and failed requests do not alter the displayed durable outcome falsely.
- **Definition of Done:** Requirement-labelled UI/service tests and Android/browser
  evidence cover correction, rejection, uncertainty, omissions, role boundaries,
  stale data, and interrupted requests. Review alone claims no ledger success.

