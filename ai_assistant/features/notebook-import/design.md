# Notebook Import — low-level design entry point

Status: typed design contracts exist; authentication, storage, API routes,
provider calls, database constraints and financial workflows are unimplemented.
The Python modules declare frozen snapshots and behavior-free interfaces. They
perform no validation or authorization and provide no runtime acceptance evidence.
Human design review precedes runtime implementation.

The [readiness decisions](decisions.md) preserve minimal import foundation scope
and per-entry reviewer confirmation. Read the [requirements](../../../docs/system_requirements.md),
[architecture responsibilities](../../../backend/docs/architecture/README.md#4-components-and-responsibilities)
and [notebook import Flow D](../../../backend/docs/architecture/README.md#flow-d--import-a-notebook-photo-later-slice)
before judging the contracts. The [execution plan](execution-plan.md#design-review-slices)
separates the requested human review decisions.

## Component contracts

| Design | Requirements | Responsibility and system connection |
| --- | --- | --- |
| [Identity and access](design-foundation.md) | SYS-002/003 | API authority and explicit user/session responsibilities |

[Diagram index](diagrams/README.md) — domain views with typed members and clickable contract definitions.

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
