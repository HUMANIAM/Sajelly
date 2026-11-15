# Notebook Import — readable class views

All classes are **planned**, not implemented. Start with the small service/repository
overview, then open the detail view for the responsibility you are reviewing.
The detailed views together retain all 24 class definitions and 32 relationships
from the original diagram; the overview intentionally shows only a subset.

## Overview

![Planned services and repositories; selective overview](classes.svg)

[Open overview at full size](classes.svg) · [Mermaid source](classes.mmd)

## Choose a detail view

| View | Review question | Full-size image / editable source |
| --- | --- | --- |
| [Identity and access](#identity-and-access) | How are users, role grants, sessions and the current actor related? | [SVG](classes-access.svg) / [Mermaid](classes-access.mmd) |
| [Submission and extraction](#submission-and-extraction) | Which services and ports handle the original image and untrusted proposals? | [SVG](classes-extraction.svg) / [Mermaid](classes-extraction.mmd) |
| [Review and confirmation](#review-and-confirmation) | Which service owns edits, exact-version confirmation and the financial transaction? | [SVG](classes-review.svg) / [Mermaid](classes-review.mmd) |
| [Source and candidate evidence](#source-and-candidate-evidence) | How do photos, leased extraction attempts and versioned candidates retain evidence? | [SVG](classes-source-data.svg) / [Mermaid](classes-source-data.mmd) |
| [Confirmed ledger history](#confirmed-ledger-history) | How are customer, candidate, reviewer decision and original photo tied to a saved entry? | [SVG](classes-data.svg) / [Mermaid](classes-data.mmd) |

Every SVG has an opaque white background, dark text and visible relationship
lines, so it can be viewed on light or dark pages. The previews are sized for
normal document reading; use the full-size link for a separate image tab.

## Identity and access

![Planned users, role grants, sessions, actor and authentication responsibilities](classes-access.svg)

`Settings` is defined here. Its reference in the extraction view is a boundary
reference to the same class, not a second configuration object.

## Submission and extraction

![Planned import orchestration, private storage, adapter and extraction result](classes-extraction.svg)

The Image Adapter has no selected or implemented provider. Proposal fields stay
nullable/uncertain; this is not a sample-validated notebook-photo format.
`ImportRepository` and `ImageStorage` have their member details here; their
boundary boxes in other views refer back to these definitions.

## Review and confirmation

![Planned candidate review and exact-version ledger confirmation dependencies](classes-review.svg)

The Ledger Service validates the current actor/version and commits the exact
decision, entry and candidate state atomically. The original candidate-first,
customer-second lock labels are retained. `ReviewDecision` is a boundary reference
here; its fields are expanded in the ledger-history view. `LedgerRepository` is
expanded here and referenced from the ledger-history view.

## Source and candidate evidence

![Planned original photo, retained extraction attempt and candidate evidence](classes-source-data.svg)

Attempt/version evidence and original-photo relationships are retained.
The `ImportRepository` boundary is expanded in the submission/extraction view.

## Confirmed ledger history

![Planned source-linked candidate, reviewer decision, customer and ledger history](classes-data.svg)

This depicts the final planned P6 schema: imported entries require real source
and decision provenance. F2 supplies core history and locking primitives;
versioned migrations add the final constraints. Candidate-to-entry uniqueness,
the decision-to-entry relationship, and the retained original source are unchanged.
`CandidateEntry` and `ImportPhoto` are boundary references whose full fields are
in the source/candidate-evidence view.

## Reading and maintenance

- A **planned boundary** box repeats an existing class for context; it does not
  remove fields or create a new implementation class. Follow the owning view above
  for its full members.
- Mermaid files own the diagrams. SVGs are generated review snapshots; regenerate
  the matching SVG after changing a source. Keep the opaque background rectangle.
- Long design notes belong in these captions and the [design](../design.md),
  rather than widening the diagram until its text becomes unreadable.
- These diagrams contain no links pretending that planned code exists. Add
  actual repository definition links with the implementing PRs.
