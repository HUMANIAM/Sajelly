# Notebook Import — planning contract

Status: proposal for Phase 1 review; not a frozen implementation contract.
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

## Boundaries requiring agreement before design freeze

`TASK-002` must resolve representative notebook fields, entry types, ambiguity,
candidate/ledger handoff, and reviewer confirmation. `SAFE-001` requires spoken
confirmation for ledger-user changes, while `IMG-004` requires per-entry import
reviewer confirmation. Do not infer a click-only exemption or force a voice flow
into import review. Record the responsible human's decision and applicable
requirements before designing the authorization path.

Measurable performance, image limits, retention/access policy, provider choice,
extraction evaluation criteria, concurrency/retry policy, and recovery boundaries
belong in the reviewed decision/design contract, grounded in samples and the
approved architecture. They are not invented as numeric promises in this plan.

## Exclusions and phase gates

No product/requirements redesign, dashboard, autonomous financial writes,
microservices, streaming audio, inventory, offline operation, automatic customer
merging, or unrequested mass approval. Missing runtime/auth/customer/ledger
capabilities remain explicit external dependencies, not implicit implementation
work. Notebook import does not replace or enlarge the first read-only release.

The current PR contains planning documents only. Classes, interfaces, sequences,
source locations, endpoints, DTOs, and owner briefs are Phase 2 deliverables after
human planning approval. Tests and code are Phase 3 deliverables after design
approval. The user's task explicitly requests requirement-labelled tests in those
future PRs; none are added or claimed now.

Acceptance criteria and DoD live once in the epic, feature records, and
[tasks](../../../product-backlog/epics/EPIC-001-notebook-import/tasks.md).
Evidence obligations live in [traceability](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md).
