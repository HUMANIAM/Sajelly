# Notebook Import — proposed sequences

All participants are planned classes or external actors, not implemented code.
See the [design](../design.md) for requirement mappings, source locations,
authorization rules, transaction ownership, and error semantics.

## Submit and deliver the original (`UX-006`, `IMG-001`, `IMG-006`, `SYS-003`)

```mermaid
sequenceDiagram
  actor C as Authorized contributor
  participant API as Thin API route
  participant A as AuthService
  participant I as ImportService
  participant S as ImageStorage
  participant DB as PostgreSQL
  C->>API: Take/choose photo and submission key
  API->>A: Verify session, contributor grant and CSRF
  A-->>API: Current Actor
  API->>I: submit_photo(actor, bounded file, key)
  I->>DB: Find own submission key
  alt Existing matching content
    DB-->>I: Durable existing submission
    I-->>C: Existing ID/status, no duplicate upload
  else New submission
    I->>I: Check decoded image and configured byte/type bounds
    I->>S: Atomically store immutable original
    S-->>I: Server-generated private key
    I->>DB: Insert photo metadata in review queue and commit
    alt Known rollback
      I->>S: Compensate only new unreferenced object
      I-->>C: Safe failure, no delivery claim
    else Committed or outcome initially unknown
      I->>DB: Reconcile by own submission key if needed
      I-->>C: Actual durable ID/status or retryable unknown result
    end
  end
  Note over API,S: Source retrieval repeats authorization, no public image-key URL
```

## Extract outside DB locks (`IMG-002`, `IMG-005`, `IMG-006`, `AD-04`)

```mermaid
sequenceDiagram
  actor R as Authorized reviewer
  participant I as ImportService
  participant S as ImageStorage
  participant X as ImageAdapter Protocol
  participant P as Configured external provider
  participant DB as PostgreSQL
  R->>I: extract(photo_id, expected extraction version)
  I->>DB: Reserve pending or failed attempt and commit lease
  I->>S: Read private original
  I->>X: extract(image) with bounded timeout/response
  X->>P: Provider-specific extraction request
  P-->>X: Proposed values or provider failure
  X-->>I: Validated ExtractionResult or safe error
  alt Valid current result
    I->>DB: Conditionally publish unreviewed candidates and uncertainty
    DB-->>I: Commit matching attempt, ledger unchanged
    I-->>R: Source and complete proposals, including zero/partial results
  else Failed, expired or stale attempt
    I->>DB: Record safe failure only for matching attempt
    I-->>R: Honest status and permitted retry, original remains inspectable
  end
  Note over I,DB: Retry failed or expired attempt only, ready candidates never reset
  Note over X,P: Concrete provider not selected, no real extraction evidence claimed
```

## Compare, correct or reject (`IMG-003`, `IMG-005`, `IMG-006`, `SAFE-005`)

```mermaid
sequenceDiagram
  actor R as Authorized reviewer
  participant UI as Review workspace
  participant V as ReviewService
  participant DB as PostgreSQL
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
  participant DB as PostgreSQL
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
