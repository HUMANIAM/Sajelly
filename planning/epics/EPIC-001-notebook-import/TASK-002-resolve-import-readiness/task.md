# TASK-002 — Resolve import readiness

[Epic](../README.md) · [Intent](../intent.md) · [Shared checks](../tasks.md) · [Decisions](decisions.md)

- **Type / owner / PR:** docs; product engineer with reviewer/ledger/platform
  owners; P2, before low-level design is frozen.
- **Description:** Inspect samples and record the unresolved decisions listed in
  `DEP-002`; confirm the evidence and delivery ownership for `DEP-001`/`DEP-003`.
- **Requirements:** `IMG-002`–`IMG-006`, `SYS-003`, `FIN-003`, `SAFE-001`–`SAFE-008`.
- **Dependencies:** Human-approved `TASK-001`; access to representative samples
  and the responsible product/ledger owners. Runtime prerequisites may remain
  explicitly blocked while their interfaces are agreed for design.
- **Acceptance criteria:** The sample-derived entry contract and confirmation
  interpretation have explicit owner decisions; entry types, limits, retention,
  accuracy/latency measurement, and provider failure/retry expectations are
  recorded; unavailable runtime/ledger evidence is listed as blocked, not ready.
- **Definition of Done:** Product/ledger owners approve the decision record; all
  design-critical questions are closed before `TASK-003` is approved. Broader
  prerequisite delivery remains separately authorized and visible in the graph.

