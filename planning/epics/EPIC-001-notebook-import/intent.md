# Notebook Import — intent and engineering handover

## Intent

Ibrahim, contributing as the technical engineer, wants to deliver Sajelly's first
working feature: Notebook Import. A user uploads an image of handwritten records,
reviews extracted text, approves, corrects, or rejects it, submits the approved
text, and retrieves it later.

This activity also demonstrates how engineers contribute to Sajelly through
focused code, tests, documentation, commits, and PRs. Work proceeds sequentially,
with Ibrahim reviewing and approving each step.

| Handover field | Agreed intent |
| --- | --- |
| Activity ID | `EPIC-001-notebook-import` |
| Title | Deliver Notebook Import's first working backend flow |
| Type | `feature` |
| Goal | Deliver upload, extraction, contributor review, submission, persistence, and retrieval through the backend. |
| Reason | Make handwritten records retrievable while preserving contributor control, and provide a clear contribution example. |
| Product references | [Product definition](../../../docs/product_definition.md); [IMG-001–IMG-009](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#21-notebook-import-img) and [IMG-011](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#img-011--use-the-first-slice-without-sign-in) apply to the first slice. [IMG-010](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#img-010--protect-notebook-records) is deferred. |
| Constraints | Sajelly is self-contained; Web Academy is an engineering reference, not a dependency. Preserve the existing backend and provider-adapter boundaries. |
| Next specialist | Ibrahim, the technical engineer, owning backend analysis and design. |
| Requested work | Assess the existing backend against this intent and current requirements, identify decisions and prerequisites, reconcile outdated architecture scope, and propose a focused delivery sequence for review before implementation. |

## Category

`feature`

## Expected outcome

A working backend allows any user to review extracted text against its
source image, correct or reject it, and submit approved text. It persists exactly
the approved, submitted text with a source-image reference and retrieves that
text after reopening the application or restarting the backend.

## Scope

Include backend image upload, text extraction, review operations, approval or
rejection, submission, persistence, retrieval, and access without sign-in. Verify the
flow through integration tests and document the contribution for reviewers.

No accounts, sign-in, assigned roles, or user-based record isolation are required
in the first slice. Any user can access any saved first-slice record and its source
image. Contributor and reviewer are workflow responsibilities, not access roles.
Authorization is deferred; approval and submission still control persistence.

Provide a reusable `adapters/image_to_text/` component with a provider-independent
interface and one OpenAI implementation. Notebook Import must depend on that
interface rather than directly on OpenAI, allowing a later provider replacement.
The technical engineer owns the detailed interface and implementation choices.

Proposed text and corrections remain temporary until approval and submission;
unapproved text must not be durably stored. Retain the source-image reference
needed by an approved record. Image handling and retention details remain design
questions rather than assumed decisions.

Exclude frontend and Android implementation, financial entry interpretation,
customer registration, balance calculation, voice, and conversational queries.
Preserve the legacy notebook-import artifacts as reference; their broader
financial scope and former delivery sequence do not define this activity.

## Completion conditions

The following are future acceptance obligations, not executed results:

- Integration tests demonstrate upload, extraction, review, approval, submission,
  and retrieval through the real backend flow.
- Corrected text is saved exactly as approved; rejected, unapproved, or
  unsubmitted text is not persisted.
- Approved text remains linked to its source image and can be retrieved after
  restarting the backend.
- Incomplete or uncertain extraction and failed extraction or saving are visible;
  missing content is not invented and unsuccessful saves do not report success.
- Users can complete the workflow without signing in or receiving an assigned
  role, and any user can retrieve any saved first-slice record and its source image.
- Notebook Import uses the provider-independent interface, with an OpenAI
  implementation behind it. Verification distinguishes provider substitutes from
  actual provider execution.
- Code, tests, documentation, commits, and PRs remain focused and reviewable under
  Sajelly's guides; each step receives the engineer's review and approval.

## Open questions

The next specialist must resolve these at the appropriate analysis/design step:

- How does the backend carry temporary review state and bind submission to the
  exact text approved by the reviewer?
- How are source images handled before submission, after rejection or failure,
  and while referenced by saved records?
- Which representative images, expected transcriptions, and uncertainty examples
  establish extraction acceptance, and how will real OpenAI execution be checked?
- Which architecture statements need alignment with the current reviewed-text
  requirements? The draft still describes imports as later financial-ledger work.

## References

- [Product definition](../../../docs/product_definition.md) owns user intent
  and records the first slice's shared access without sign-in.
- The system requirements
  [IMG-001–IMG-009](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#21-notebook-import-img)
  and [IMG-011](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#img-011--use-the-first-slice-without-sign-in)
  define first-slice behavior; [IMG-010](https://github.com/HUMANIAM/Sajelly/blob/12504e43630fb3bbef5de6d3fc439342d2dde254/docs/system_requirements.md#img-010--protect-notebook-records)
  retains its authorization meaning for later slices. This handover does not replace them.
- [Backend architecture](../../../docs/architecture/README.md),
  especially `AD-01`, `AD-04`, and `AD-09`, supplies structural context. Its older
  release order, access assumptions, and financial-import flow require reconciliation
  with current product intent and requirements before implementation.
- [Intent Clarification role](https://github.com/HUMANIAM/Zorba/blob/main/roles/intent_clarification.md),
  [Engineering Activity contract](https://github.com/HUMANIAM/Zorba/blob/main/roles/engineering_activity.md), and
  [Sajelly engineering guides](https://github.com/HUMANIAM/Zorba/blob/main/guides/README.md) govern this handover.
- [Legacy planning entry point](TASK-001-plan-notebook-import/definition.md) preserves earlier work as reference.

## Changeset intentions

The current documentation slice records this agreed intent and aligns the product
definition and system requirements with shared first-slice access without sign-in.
Dependency: none. Reviewer focus: backend-only scope, temporary unapproved text,
open access, provider independence, requirement coverage, and open decisions.
It introduces no implementation or test code.

Analysis/design and implementation are subsequent steps requiring the engineer's
review and approval. The technical engineer will define their PR slices and
dependencies before implementation. Existing unrelated backend work remains
outside this documentation changeset.
