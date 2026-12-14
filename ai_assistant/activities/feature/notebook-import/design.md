# Notebook Import — low-level design entry point

Status: typed design contracts exist; authentication, storage, API routes,
provider calls, database constraints and financial workflows are unimplemented.
The Python modules declare frozen snapshots and behavior-free interfaces. They
perform no validation or authorization and provide no runtime acceptance evidence.
Contributor design review precedes runtime implementation.

The [readiness decisions](../../../../planning/epics/EPIC-001-notebook-import/TASK-002-resolve-import-readiness/decisions.md) preserve minimal import foundation scope
and per-entry reviewer confirmation. Read the [requirements](../../../docs/system_requirements.md),
[architecture responsibilities](../../../backend/docs/architecture/README.md#4-components-and-responsibilities)
and [notebook import Flow D](../../../backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice)
before judging the contracts. The [execution plan](../../../../planning/epics/EPIC-001-notebook-import/TASK-001-plan-notebook-import/execution-plan.md#design-review-slices)
separates the requested contributor review decisions.

## Component contracts

| Design | Requirements | Responsibility and system connection |
| --- | --- | --- |
| [Identity and access](design-foundation.md) | SYS-002/003 | API authority and explicit user/session responsibilities |
| [Private photo submission](design-intake.md) | IMG-001/006, SYS-003 | Immutable private source delivery and storage compensation |
| [Photo submission and extraction](design-intake.md) | IMG-001/002/005/006 | Private source delivery and untrusted adapter proposals |
| [Source and candidate evidence](design-intake.md) | IMG-001/005/006, DATA-006 | Retained photos, leased attempts and versioned candidates |
| [Candidate review and ledger confirmation](design-confirmation.md) | IMG-003/004, SAFE-002–008 | Edit/reject responsibilities and the ledger transaction owner |
| [Confirmed ledger history](design-confirmation.md) | DATA-001–006, CUS-004/006 | Exact reviewer decisions and immutable source-linked entries |

[Diagram index](diagrams/README.md) — domain views with typed members and clickable contract definitions.

[Verification allocation](design-verification.md) defines future requirement-labelled proof; [validation evidence](design-validation.md) records only checks actually executed.

![Import component responsibilities](diagrams/component-overview.svg)

## Contract definitions

These links point to real design declarations, not implemented runtime classes.
Each declaration carries requirement IDs; the focused designs connect it to the
architecture component and its future runtime target. Diagram views select
members for readability: `?` means Optional, `Tuple` is immutable, and `(...)`
omits parameters whose complete typed signature is in the linked definition.

| Definition | Contract module |
| --- | --- |
| `Settings` | [foundation:22](../../../backend/src/notebook_import_design/foundation.py#L22) |
| `User` | [foundation:46](../../../backend/src/notebook_import_design/foundation.py#L46) |
| `UserRoleGrant` | [foundation:56](../../../backend/src/notebook_import_design/foundation.py#L56) |
| `AuthSession` | [foundation:64](../../../backend/src/notebook_import_design/foundation.py#L64) |
| `Actor` | [foundation:77](../../../backend/src/notebook_import_design/foundation.py#L77) |
| `LoginRequest` | [foundation:85](../../../backend/src/notebook_import_design/foundation.py#L85) |
| `SessionView` | [foundation:93](../../../backend/src/notebook_import_design/foundation.py#L93) |
| `AuthenticatedSession` | [foundation:104](../../../backend/src/notebook_import_design/foundation.py#L104) |
| `PageQuery` | [foundation:112](../../../backend/src/notebook_import_design/foundation.py#L112) |
| `ErrorEnvelope` | [foundation:120](../../../backend/src/notebook_import_design/foundation.py#L120) |
| `AuthRepository` | [foundation:129](../../../backend/src/notebook_import_design/foundation.py#L129) |
| `AuthService` | [foundation:145](../../../backend/src/notebook_import_design/foundation.py#L145) |
| `ImageContent` | [extraction:26](../../../backend/src/notebook_import_design/extraction.py#L26) |
| `UploadSubmission` | [extraction:34](../../../backend/src/notebook_import_design/extraction.py#L34) |
| `StoredImage` | [extraction:42](../../../backend/src/notebook_import_design/extraction.py#L42) |
| `ImportPhoto` | [extraction:52](../../../backend/src/notebook_import_design/extraction.py#L52) |
| `ExtractionAttempt` | [extraction:69](../../../backend/src/notebook_import_design/extraction.py#L69) |
| `CandidateProposal` | [extraction:89](../../../backend/src/notebook_import_design/extraction.py#L89) |
| `ExtractionResult` | [extraction:105](../../../backend/src/notebook_import_design/extraction.py#L105) |
| `CandidateEntry` | [extraction:114](../../../backend/src/notebook_import_design/extraction.py#L114) |
| `CandidateEditRequest` | [extraction:134](../../../backend/src/notebook_import_design/extraction.py#L134) |
| `RejectEntryRequest` | [extraction:151](../../../backend/src/notebook_import_design/extraction.py#L151) |
| `ExtractionRequest` | [extraction:158](../../../backend/src/notebook_import_design/extraction.py#L158) |
| `ImportView` | [extraction:165](../../../backend/src/notebook_import_design/extraction.py#L165) |
| `ImportPage` | [extraction:182](../../../backend/src/notebook_import_design/extraction.py#L182) |
| `CandidateView` | [extraction:190](../../../backend/src/notebook_import_design/extraction.py#L190) |
| `CandidatePage` | [extraction:210](../../../backend/src/notebook_import_design/extraction.py#L210) |
| `ImportDetail` | [extraction:218](../../../backend/src/notebook_import_design/extraction.py#L218) |
| `ExtractionView` | [extraction:226](../../../backend/src/notebook_import_design/extraction.py#L226) |
| `SubmissionOutcome` | [extraction:239](../../../backend/src/notebook_import_design/extraction.py#L239) |
| `ImageStorage` | [extraction:246](../../../backend/src/notebook_import_design/extraction.py#L246) |
| `ImageAdapter` | [extraction:260](../../../backend/src/notebook_import_design/extraction.py#L260) |
| `ImportRepository` | [extraction:270](../../../backend/src/notebook_import_design/extraction.py#L270) |
| `ImportService` | [extraction:318](../../../backend/src/notebook_import_design/extraction.py#L318) |
| `Customer` | [confirmation:25](../../../backend/src/notebook_import_design/confirmation.py#L25) |
| `ReviewedSnapshot` | [confirmation:34](../../../backend/src/notebook_import_design/confirmation.py#L34) |
| `ReviewDecision` | [confirmation:47](../../../backend/src/notebook_import_design/confirmation.py#L47) |
| `LedgerEntry` | [confirmation:60](../../../backend/src/notebook_import_design/confirmation.py#L60) |
| `ConfirmEntryRequest` | [confirmation:84](../../../backend/src/notebook_import_design/confirmation.py#L84) |
| `CustomerView` | [confirmation:91](../../../backend/src/notebook_import_design/confirmation.py#L91) |
| `CustomerPage` | [confirmation:100](../../../backend/src/notebook_import_design/confirmation.py#L100) |
| `LedgerEntryView` | [confirmation:108](../../../backend/src/notebook_import_design/confirmation.py#L108) |
| `LedgerEntryPage` | [confirmation:124](../../../backend/src/notebook_import_design/confirmation.py#L124) |
| `ImportConfirmationView` | [confirmation:132](../../../backend/src/notebook_import_design/confirmation.py#L132) |
| `ReviewService` | [confirmation:142](../../../backend/src/notebook_import_design/confirmation.py#L142) |
| `LedgerRepository` | [confirmation:158](../../../backend/src/notebook_import_design/confirmation.py#L158) |
| `LedgerService` | [confirmation:178](../../../backend/src/notebook_import_design/confirmation.py#L178) |
