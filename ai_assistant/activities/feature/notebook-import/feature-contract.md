# Notebook Import — planning contract

Status: Phase 2 design proposal; not yet a frozen implementation contract.
Scope owner: [EPIC-001](../../../product-backlog/epics/EPIC-001-notebook-import/README.md).

## Goal and boundary

Deliver photo submission, candidate extraction, individual review, and confirmed
ledger import. Preserve the existing Photo Import Handler, external Image
Adapter, Ledger Service, and Ledger Store responsibilities in one backend.
No OCR result, displayed acceptance state, or model assertion authorizes a write.

## Preserved behavior

- Keep the main voice screen simple; put review/administration in a separate view.
- Retain the source image, uncertainty, entry-by-entry decisions, financial
  provenance, and persistent financial history.
- Compare the complete original page with candidates, including zero/partial
  results and possible omissions. Do not promise automatic omission detection.
- Let only authorized responsibilities submit, inspect, review, and save.
- Let only the Ledger Service enforce customer and financial rules and commit
  entries. A stale, rejected, modified, or previously consumed confirmation cannot
  authorize a new mutation; retries reconcile with durable results.
- Preserve opening-balance semantics for old amount-owed-only records. Supported
  additional entry types must be agreed from samples and ledger capability.

## Approved implementation scope and confirmation

The engineer explicitly approved the minimal import runtime/access/customer/ledger
foundation and individual reviewer confirmation without additional spoken
confirmation. The [decision record](decisions.md) preserves both answers.
The separate foundation PRs are now part of this delivery; a full voice app and
release-order changes remain excluded. Review must bind the exact current entry
to a real authorized reviewer, never rely on an OCR assertion or UI flag alone.

## Boundaries requiring agreement before acceptance

`TASK-002` still requires representative notebook fields/entry types to be checked
against actual samples before a notebook-specific format or extraction targets
are fixed. The proposed internal candidate/ledger handoff is documented in the
LLD; unknown values stay unknown and cannot authorize a write.

Measurable performance, image limits, retention/access policy, provider choice,
extraction evaluation criteria, concurrency/retry policy, and recovery boundaries
belong in the reviewed decision/design contract, grounded in samples and the
approved architecture. They are not invented as numeric promises in this plan.

## Exclusions and phase gates

No product/requirements redesign, dashboard, autonomous financial writes,
microservices, streaming audio, inventory, offline operation, automatic customer
merging, or unrequested mass approval. Missing runtime/auth/customer/ledger
capabilities are now explicitly approved minimal foundation work, delivered in
focused prerequisite PRs. Notebook import does not replace or enlarge the first
read-only release.

The readiness PR records scope and confirmation decisions. Separate component
design PRs introduce typed design-only DTOs/interfaces, diagrams and source links;
these contracts contain no workflow implementation. Application behavior and tests
remain Phase 3 deliverables after design review. The user's task explicitly
requests requirement-labelled tests in those future PRs; none are added or
claimed by this design change.

Acceptance criteria and DoD live once in the epic, feature records, and
[tasks](../../../product-backlog/epics/EPIC-001-notebook-import/tasks.md).
Evidence obligations live in [traceability](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md).
