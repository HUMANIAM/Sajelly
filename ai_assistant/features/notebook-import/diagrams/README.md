# Notebook Import — component diagrams

Typed design declarations exist; runtime behavior remains unimplemented.
Each diagram explains a domain responsibility in the existing single-backend
architecture. Follow a class link for its real typed contract, and the focused
design for requirement IDs, architecture sections and runtime target locations.
Sources and generated images are kept together; white backgrounds work on light
and dark review pages. Selected members appear in each image; full parameter
types and additional DTOs are in the linked Python definitions.

## Choose the responsibility to review

| View | Review question | Design / image / source |
| --- | --- | --- |
| Identity and access | API authority and explicit user/session responsibilities? | [Design](../design-foundation.md) / [SVG](identity-and-access.svg) / [Source](identity-and-access.mmd) |

## Identity and access

API authority and explicit user/session responsibilities. Requirements: `SYS-002/003`.

![Identity and access](identity-and-access.svg)

[Read responsibilities and architecture links](../design-foundation.md) / [Open full size](identity-and-access.svg).

Reference boxes reuse the linked class; they do not define another implementation. Regenerate each image after changing its editable source and inspect the actual export at normal document width.
