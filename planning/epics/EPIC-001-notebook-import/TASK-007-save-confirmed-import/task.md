# TASK-007 — Save confirmed import

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

- **Feature / type / owner / PR:** `FEAT-003`; feature; import/ledger owners; P6.
- **Description:** Pass one exactly confirmed candidate through the Ledger
  Service and preserve its original image and confirmation evidence.
- **Requirements:** `IMG-004`, `DATA-001`–`DATA-006`, `FIN-003`, `FIN-004`, `CUS-004`,
  `CUS-006`, `SAFE-002`–`SAFE-008`; `SAFE-001` as decided by the owners.
- **Dependencies:** `TASK-006`; satisfied `DEP-003`; approved confirmation contract.
- **Acceptance criteria:** Only the exact confirmed valid entry is saved with a
  durable authorized photo reference; unreviewed/rejected/changed/ambiguous
  entries save nothing; amount-owed-only input can become an opening balance;
  financial constraints remain ledger-owned; concurrent/replayed confirmation
  creates at most one financial entry; commit failure cannot report success.
- **Definition of Done:** Requirement-labelled real service/database tests prove
  entry, confirmation, photo, balance/history, rollback, and concurrency state;
  class diagrams link to actual definitions; no direct handler/client/model DB bypass.

