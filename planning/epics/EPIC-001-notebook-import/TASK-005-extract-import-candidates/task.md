# TASK-005 — Extract import candidates

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

- **Feature / type / owner / PR:** `FEAT-001`; feature; import service/adapter owners; P4.
- **Description:** Use the Image Adapter to turn the stored image into proposed
  entries with source association and visible uncertainty, without ledger writes.
- **Requirements:** `IMG-002`, `IMG-005`, `IMG-006`, `DATA-006`, `SYS-003`.
- **Dependencies:** `TASK-004`; approved `DEP-002` sample/entry/provider agreement.
- **Acceptance criteria:** Readable information becomes unreviewed candidates;
  unreadable/missing fields and zero results stay visible without fabricated
  values; malformed/provider-timeout/retry outcomes are honest and recoverable;
  extracting again never confirms or saves financial entries.
- **Definition of Done:** Requirement-labelled adapter/service tests and a
  controlled real-provider sample evaluation meet the approved measured targets;
  source and uncertainty remain available for review; the ledger is unchanged.

