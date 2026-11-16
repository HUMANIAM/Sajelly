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
| Private photo submission | Immutable private source delivery and storage compensation? | [Design](../design-intake.md) / [SVG](photo-submission.svg) / [Source](photo-submission.mmd) |
| Photo submission and extraction | Private source delivery and untrusted adapter proposals? | [Design](../design-intake.md) / [SVG](photo-extraction.svg) / [Source](photo-extraction.mmd) |
| Source and candidate evidence | Retained photos, leased attempts and versioned candidates? | [Design](../design-intake.md) / [SVG](source-candidate-evidence.svg) / [Source](source-candidate-evidence.mmd) |

## Identity and access

API authority and explicit user/session responsibilities. Requirements: `SYS-002/003`.

![Identity and access](identity-and-access.svg)

[Read responsibilities and architecture links](../design-foundation.md) / [Open full size](identity-and-access.svg).

## Private photo submission

Immutable private source delivery and storage compensation. Requirements: `IMG-001/006, SYS-003`.

![Private photo submission](photo-submission.svg)

[Read responsibilities and architecture links](../design-intake.md) / [Open full size](photo-submission.svg).

Image Adapter output is untrusted; nullable values stay unknown. No provider or notebook format has been sample-validated. `Settings` references the identity/access contract.

## Photo submission and extraction

Private source delivery and untrusted adapter proposals. Requirements: `IMG-001/002/005/006`.

![Photo submission and extraction](photo-extraction.svg)

[Read responsibilities and architecture links](../design-intake.md) / [Open full size](photo-extraction.svg).

Image Adapter output is untrusted; nullable values stay unknown. No provider or notebook format has been sample-validated. `Settings` references the identity/access contract.

## Source and candidate evidence

Retained photos, leased attempts and versioned candidates. Requirements: `IMG-001/005/006, DATA-006`.

![Source and candidate evidence](source-candidate-evidence.svg)

[Read responsibilities and architecture links](../design-intake.md) / [Open full size](source-candidate-evidence.svg).

Image Adapter output is untrusted; nullable values stay unknown. No provider or notebook format has been sample-validated. `Settings` references the identity/access contract.

Reference boxes reuse the linked class; they do not define another implementation. Regenerate each image after changing its editable source and inspect the actual export at normal document width.
