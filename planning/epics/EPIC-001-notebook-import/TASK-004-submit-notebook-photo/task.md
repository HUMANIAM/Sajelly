# TASK-004 — Submit notebook photo

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md)

- **Feature / type / owner / PR:** `FEAT-001`; feature; frontend/backend owners; P3.
- **Description:** Deliver the small camera entry point, take/choose/cancel
  behavior, authorized upload, durable original image, and reviewer delivery.
- **Requirements:** `UX-006`, `IMG-001`, `IMG-006`, `SYS-001`, `SYS-003`.
- **Dependencies:** Approved `TASK-003`; satisfied `DEP-001` and relevant `DEP-002`
  limits/access/retention decisions.
- **Acceptance criteria:** An Android contributor can take or choose a photo
  and the authorized reviewer can retrieve the original; cancellation and invalid
  uploads do not claim delivery; denied access, interrupted upload, and storage/DB
  failure leave no exposed orphan image and no financial change.
- **Definition of Done:** Requirement-labelled upload/access integration tests,
  Android camera/file-picker checks, and persistence/failure evidence pass;
  actual implemented classes and task/commit/PR links are recorded.

