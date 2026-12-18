# Photo submission and extraction sequences

Purpose: retain private source evidence and publish only untrusted proposals.
Requirements: `UX-006`, `IMG-001`, `IMG-002`, `IMG-005`, `IMG-006`, `SYS-003`.
Architecture: [Flow D](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice)
and [component responsibilities](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#4-components-and-responsibilities).
Typed interface: [extraction.py](../notebook_import_design/extraction.py).
Domain rules: [photo intake and extraction](../design-intake.md).
Participants describe the contract only; no runtime execution is claimed.

## Submit and deliver the original (`UX-006`, `IMG-001`, `IMG-006`, `SYS-003`)

```mermaid
sequenceDiagram
  actor C as Authorized contributor
  participant API as Thin API route
  participant A as AuthService
  participant I as ImportService
  participant S as ImageStorage
  participant DB as SQLite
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
  participant DB as SQLite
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
