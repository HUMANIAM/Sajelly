# Individual entry review and ledger confirmation sequences

Purpose: distinguish candidate correction/rejection from exact authorization and
atomic financial commit. This depicts import review, not a PR-review procedure.
Requirements: `IMG-003`, `IMG-004`, `IMG-005`, `IMG-006`, `DATA-006`, `SAFE-002`–`SAFE-008`.
Architecture: [Flow D](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice)
and [financial safety](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#9-safety-and-inspection).
Typed interface: [confirmation.py](../notebook_import_design/confirmation.py).
Domain rules: [individual review and confirmed import](../design-confirmation.md).
Participants describe the contract only; no runtime execution is claimed.

## Compare, correct or reject (`IMG-003`, `IMG-005`, `IMG-006`, `SAFE-005`)

```mermaid
sequenceDiagram
  actor R as Authorized reviewer
  participant UI as Review workspace
  participant V as ReviewService
  participant DB as SQLite
  R->>UI: Compare original page and all proposals
  UI->>V: Replace complete editable snapshot or reject, expected version
  V->>DB: Load current candidate and verify photo association
  alt Pending state and expected version match
    V->>DB: Conditional edit/reject and version increment, commit
    DB-->>V: Actual stored outcome
    V-->>UI: Updated version/state, no ledger success claim
  else Stale version or rejected/imported state
    V-->>UI: Conflict, reload before another decision
  end
  Note over UI,DB: Missing or unclear values remain unresolved, no automatic customer choice
  Note over R,UI: Administrator can inspect original for omissions without reviewer mutation grant
```

## Exact reviewer confirmation and durable replay (`IMG-004`, `DATA-006`, `SAFE-002`–`SAFE-008`)

```mermaid
sequenceDiagram
  actor R as Authorized reviewer
  participant UI as Review workspace
  participant L as LedgerService
  participant IR as ImportRepository
  participant LR as LedgerRepository
  participant DB as SQLite
  R->>UI: Explicitly confirm displayed single entry
  UI->>L: confirm_import(actor, candidate_id, expected_version)
  L->>DB: Begin financial transaction
  L->>IR: Lock current candidate first
  IR->>DB: SELECT candidate FOR UPDATE
  alt Existing imported outcome matches original reviewer/version
    L->>LR: Read existing decision and ledger result
    L-->>UI: Verified replay, no new financial entry
  else Pending candidate and exact expected version
    L->>L: Verify current permission, source, identity and complete snapshot
    L->>LR: Lock resolved customer second
    LR->>DB: SELECT customer FOR UPDATE
    L->>LR: Recompute history balance under customer lock
    L->>L: Validate financial rules and payment limit
    L->>DB: Insert immutable decision and ledger entry, mark candidate imported
    L->>DB: Commit once, unique candidate/decision constraints apply
    alt Commit succeeds
      L-->>UI: Durable ledger entry and imported state
    else Known rollback or uncertain response
      L-->>UI: Failure or unknown outcome, never optimistic success
      UI->>L: Authorized status read or exact-version retry
      L-->>UI: Reconcile actual durable outcome without duplicate insert
    end
  else Rejected, stale, changed or mismatched confirmation
    L->>DB: Roll back without a financial mutation
    L-->>UI: Conflict, review current state again
  end
  Note over L,DB: No provider/network call while candidate/customer financial locks are held
  Note over UI,DB: Saved entries and sources survive restart, later corrections preserve original history
```
