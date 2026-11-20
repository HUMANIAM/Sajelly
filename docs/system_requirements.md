# Sajelly — System Requirements

**Status:** Proposed

**Current feature:** Speech Entry (proposal for review). Notebook Import is deferred.

## 1. Purpose

This document defines the observable, testable behavior Sajelly must provide to meet its [Product Definition](product_definition.md).

Requirements are organized by feature. Each feature has its own section and requirement IDs, allowing Sajelly to grow without restructuring existing requirements.

Every requirement defines:

- **ID:** A stable reference for design, implementation, and tests.
- **Product reference:** The product need it supports. Requirements inherit their feature's product reference unless a more specific link is given.
- **Requirement:** What the system must do.
- **Acceptance criteria:** Observable conditions that demonstrate the requirement is satisfied.

Requirements describe expected behavior, not implementation technologies or software design.

## 2. Features

### 2.1 Notebook Import (IMG)

**Product reference:** [Product Definition — Notebook Import](product_definition.md#notebook-import)

**Goal:** Allow users to digitize handwritten notebook records through text extraction, human review, and controlled persistence.

**First-slice access:** Any user can use Notebook Import and access any first-slice record or its source image without an account, sign-in, assigned role, or user-based record isolation. Contributor and reviewer describe workflow responsibilities, not access permissions.

**Applicable requirements:** [IMG-001–IMG-009](#21-notebook-import-img) and [IMG-011](#img-011--use-the-first-slice-without-sign-in). [IMG-010](#img-010--protect-notebook-records) is deferred beyond this slice; its ID retains its authorization meaning.

#### IMG-001 — Upload notebook image

**Requirement**

Sajelly shall allow an image contributor to select and submit a notebook image for text extraction.

**Acceptance criteria**

- **Given** a user selects a supported image, **when** they submit it, **then** Sajelly accepts it for processing.
- **Given** an image cannot be accepted, **when** submission is attempted, **then** Sajelly informs the user and does not proceed with extraction.

#### IMG-002 — Extract proposed text

**Requirement**

Sajelly shall extract text from a submitted notebook image and present the result as a proposal, not an approved record.

**Acceptance criteria**

- **Given** an accepted notebook image, **when** extraction succeeds, **then** Sajelly presents the extracted text for review.
- **Given** extracted text awaiting review, **when** the user retrieves approved records, **then** the unapproved proposal does not appear as an approved record.
- **Given** extraction fails, **when** the failure occurs, **then** Sajelly informs the user rather than presenting invented text.
- **Given** extraction returns no readable text, **when** the result is presented, **then** Sajelly makes the empty result visible rather than reporting a completed import.

#### IMG-003 — Review extracted text

**Requirement**

Sajelly shall allow an import reviewer to compare the proposed text with its original notebook image before approval.

**Acceptance criteria**

- **Given** a proposal exists, **when** the reviewer opens it, **then** the proposed text and its source image are available for comparison.

#### IMG-004 — Correct proposed text

**Requirement**

Sajelly shall allow an import reviewer to edit the proposed text before approval and submission.

**Acceptance criteria**

- **Given** a proposal contains incorrect text, **when** the reviewer edits it, **then** the corrected text is presented for review.
- **Given** the reviewer modifies a proposal, **when** the modification is not yet approved and submitted, **then** it does not change any approved record.

#### IMG-005 — Approve or reject

**Requirement**

Sajelly shall allow an import reviewer to approve or reject a proposed text. Approval must apply to the exact text being reviewed.

**Acceptance criteria**

- **Given** a proposal is ready for review, **when** the reviewer approves it, **then** that exact version is eligible for submission. Approval alone does not persist it.
- **Given** a proposal is rejected, **when** the rejection is completed, **then** the proposal cannot be submitted as an approved record.
- **Given** approved text is modified before submission, **when** the reviewer attempts to submit it, **then** Sajelly requires approval of the modified text.

#### IMG-006 — Handle uncertain extraction

**Requirement**

Sajelly shall make unreadable or uncertain extracted content visible to the reviewer rather than presenting invented information as fact.

**Acceptance criteria**

- **Given** extraction identifies uncertain or unreadable content, **when** the proposal is displayed, **then** the reviewer can identify the uncertainty.
- **Given** content cannot be extracted, **when** the result is presented, **then** Sajelly does not invent missing text.
- **Given** extraction returns partial text with reported uncertainty, **when** the result is presented, **then** the readable text and reported uncertainty remain visible for review. This does not promise automatic detection of every omission.

#### IMG-007 — Persist approved text

**Requirement**

Sajelly shall persist exactly the reviewed and approved text when the reviewer submits it, maintaining a reference to the source image. Proposed text and corrections remain temporary until both approval and submission; unapproved, rejected, or unsubmitted text shall not be durably stored.

**Acceptance criteria**

- **Given** the reviewer has approved text, **when** they submit it successfully, **then** Sajelly saves exactly that approved text.
- **Given** the reviewer corrected the original proposal, **when** the corrected text is approved and submitted, **then** the saved record contains the corrected text.
- **Given** text is unapproved or rejected, **when** submission is attempted, **then** no notebook text is persisted.
- **Given** proposed or corrected text has not been submitted, **when** review ends or the backend restarts, **then** that text has not been durably stored, even if it was approved.
- **Given** an approved record is saved, **when** it or its source image is retrieved, **then** it remains linked to the correct original image and that image is accessible.

#### IMG-008 — Retrieve saved text

**Requirement**

Sajelly shall allow any user to retrieve previously saved notebook text without signing in, as defined by [IMG-011](#img-011--use-the-first-slice-without-sign-in).

**Acceptance criteria**

- **Given** text was successfully saved, **when** the user retrieves the record, **then** Sajelly returns the saved text unchanged.
- **Given** the application has been closed and reopened, **when** the user retrieves the same record, **then** the saved text remains available.
- **Given** the backend has restarted, **when** any user retrieves the saved record and its source image, **then** the text is unchanged and the correct source image remains accessible.

#### IMG-009 — Communicate save results

**Requirement**

Sajelly shall inform the reviewer whether a submission was successfully saved or failed. It shall confirm success only after persistence is confirmed.

**Acceptance criteria**

- **Given** a submission succeeds, **when** saving completes, **then** Sajelly confirms the record was saved.
- **Given** saving fails, **when** the operation ends, **then** Sajelly communicates the failure and does not claim that the record was saved.
- **Given** a save outcome cannot be confirmed, **when** the operation ends, **then** Sajelly communicates that the outcome is unconfirmed and does not claim success.

#### IMG-010 — Protect notebook records

**Status:** Deferred beyond the first slice. This requirement retains its authorization meaning; it is not part of first-slice acceptance. First-slice access is defined by [IMG-011](#img-011--use-the-first-slice-without-sign-in).

**Product reference:** [Product principles — Privacy and Human Control](product_definition.md#4-product-principles)

**Requirement**

Sajelly shall restrict access to notebook images, proposed text, review actions, and approved records to authorized users.

**Acceptance criteria — future slices only**

- **Given** an authorized user, **when** they perform an action permitted by their responsibility, **then** Sajelly allows the action.
- **Given** an unauthorized user, **when** they attempt to access notebook data or perform a restricted action, **then** Sajelly denies the operation.
- **Given** a user is not authorized to approve an import, **when** they attempt approval or submission, **then** no approved record is created.

#### IMG-011 — Use the first slice without sign-in

**Product reference:** [Notebook Import — First slice scope](product_definition.md#first-slice-scope)

**Requirement**

Sajelly shall allow any user to use the complete Notebook Import workflow without an account, sign-in, or assigned role. Any user may access any first-slice saved record and its source image; records are not separated by user identity. Human approval and submission remain required by [IMG-005](#img-005--approve-or-reject) and [IMG-007](#img-007--persist-approved-text).

**Acceptance criteria**

- **Given** a user has no account and has not signed in, **when** they upload, review, correct, approve or reject, submit approved text, or retrieve saved text, **then** those actions are available without credentials or an assigned role, subject to the workflow's approval and submission rules.
- **Given** a first-slice record was saved by another user, **when** a user who has not signed in requests it or its source image, **then** Sajelly returns the saved text or source image without an ownership check.

### 2.2 Speech Entry (SP)

**Product reference:** [Speech Entry](product_definition.md#speech-entry).
**Intent:** [Speech backend handover](../ai_assistant/activities/feature/speech-entry/intent.md).
**Status:** Analysis proposal awaiting Ibrahim's review. The
[open questions](#speech-entry-open-questions) must be resolved before treating
the affected requirements as agreed. Architecture is the next phase after
analysis approval; this document chooses no components, APIs, or storage design.

**Scope:** Backend support for one new customer per initial recording, structured
review, typed and spoken corrections, unfinished-entry resumption, and explicit
confirmation. Building the form or green button, updating saved customers,
multiple customers in one recording, notebook processing, and voice confirmation
are outside this activity. Speech does not inherit Notebook Import's shared
access or other feature-specific policies.

**Current observation:** The [backend](../backend/src/app.py) exposes health only;
the speech journey cannot currently be exercised. The
[four recordings and expected outputs](../product-backlog/data/voice_entry/audio_transcript.json)
are acceptance references supplied by the user, not recognition results.

#### SP-001 — Submit one new customer recording

**Product reference:** [One customer](product_definition.md#speech-001--describe-one-new-customer).

Sajelly shall accept a complete recording describing one new customer with one
or more products, producing a draft for review rather than a saved customer.

**Acceptance conditions**

- **Given** each of the four supplied recordings, **when** Sajelly processes it into a proposal, **then** its name, products, total, paid, remaining, and currency match the linked expected output.
- **Given** one customer with several products, **when** a proposal is returned, **then** all those products remain together in that customer's draft.
- **Given** a recording has been processed, **when** the user has not explicitly confirmed, **then** no customer is saved, even if the proposal is complete.

#### SP-002 — Return structured details and explicit issues

**Product reference:** [Structured details](product_definition.md#speech-002--review-structured-customer-details) and [incomplete details](product_definition.md#speech-004--resolve-incomplete-or-invalid-details).

Sajelly shall return name, products, total, paid, calculated remaining balance,
EGP currency, and field-specific missing or unclear issues. Name, at least one
product, total, and paid are required; paid must be greater than zero.

**Acceptance conditions**

- **Given** known total and paid, **when** details are returned, **then** remaining equals total minus paid, calculated by Sajelly.
- **Given** processing returns partial details with missing or reported uncertainty in required fields, **when** the proposal is presented, **then** known details and the specific unresolved fields remain visible, unknown values are not invented, and saving is blocked.
- **Given** paid is zero or negative, **when** confirmation is attempted, **then** saving is blocked with an actionable field issue.
- **Given** the user supplies a missing required value, **when** the proposal is updated, **then** it shows the supplied value and any issues still unresolved; completing details does not save the customer.

#### SP-003 — Apply only explicit corrections

**Product reference:** [Voice or typing](product_definition.md#speech-003--correct-by-voice-or-typing).

Sajelly shall accept typed and spoken draft corrections, changing only stated
fields and recalculating dependent balance. Spoken corrections must explicitly
identify the customer; pronouns alone cannot authorize a change.

**Acceptance conditions**

- **Given** the طارق حسين fixture, **when** a named correction changes paid from 3,000 to 4,000, **then** remaining becomes 11,000 and name, products, and total remain unchanged.
- **Given** a correction says only “he paid 4,000,” **when** interpreted, **then** customer fields remain unchanged and clarification is requested.
- **Given** a typed correction changes only one field, **when** it is applied, **then** other fields retain their values except the dependent balance calculation.
- **Given** the reviewer clears a required value, **when** the updated proposal is returned, **then** that field is marked unresolved and saving is blocked.
- **Given** an empty correction, **when** submitted, **then** it does not claim that customer details changed.

Wrong-name handling and spoken name replacement remain open below.

#### SP-004 — Confirm the reviewed version explicitly

**Product reference:** [Green button](product_definition.md#speech-005--confirm-with-the-green-button).

Sajelly shall save only after an explicit confirmation action for the current
reviewed draft. Audio processing, voice instructions, draft storage, and
corrections shall never confirm a customer.

**Acceptance conditions**

- **Given** a valid reviewed draft, **when** the explicit confirmation succeeds, **then** exactly its reviewed details become a saved customer and success is returned only after saving is confirmed.
- **Given** another correction has changed that draft since review, **when** the stale confirmation arrives, **then** no customer is saved and the caller must review the newer details.
- **Given** a recording says “save it,” **when** it is processed, **then** no customer is confirmed.
- **Given** a customer was saved but its response was lost, **when** the same confirmation is retried, **then** no second customer is created and the result identifies the original save.

#### SP-005 — Block matching saved names

**Product reference:** [Existing name](product_definition.md#speech-006--block-an-existing-customer-name).

Sajelly shall block confirmation when the proposed name matches an already
saved customer under the agreed matching policy, without updating that customer.

**Acceptance conditions**

- **Given** an existing matching saved name, **when** a draft is confirmed, **then** saving is blocked and the existing customer is unchanged.
- **Given** two drafts whose names match, **when** both are confirmed concurrently, **then** at most one is saved; the other returns a duplicate conflict.

Matching rules and whether duplicate unfinished drafts may coexist remain open.

#### SP-006 — Resume durable unfinished work

**Product reference:** [Resumption](product_definition.md#speech-007--resume-unfinished-entries).

Sajelly shall preserve unfinished draft details, source recordings, and correction
history across closing the client and restarting the backend.

**Acceptance conditions**

- **Given** an unfinished draft with initial audio and corrections, **when** the user reopens the application after a backend restart, **then** they can find and resume the same draft with its latest details, unresolved issues, recordings, and corrections, subject to the access rules still to be agreed.
- **Given** an interrupted processing attempt, **when** the user resumes, **then** the backend exposes its actual recoverable state rather than reporting completion or losing previously acknowledged work.

#### SP-007 — Expose failures without false success

**Product reference:** [Review](product_definition.md#speech-002--review-structured-customer-details), [resolve issues](product_definition.md#speech-004--resolve-incomplete-or-invalid-details), and [confirmation](product_definition.md#speech-005--confirm-with-the-green-button).

Sajelly shall distinguish failed speech processing, unresolved details, stale
updates, and failed saving from successful processing or confirmation.

**Acceptance conditions**

- **Given** unavailable speech processing or unusable output, **when** an attempt fails, **then** no customer is saved, previously acknowledged details remain available, and the caller receives a failure it can present.
- **Given** saving fails, **when** the outcome is reported, **then** the customer has not been partially saved and Sajelly does not claim success.
- **Given** the save outcome cannot be established, **when** Sajelly reports it, **then** it identifies the outcome as unconfirmed rather than claiming a successful save.

#### Speech Entry open questions

These questions come from the handover and remain product decisions. No defaults
for access, spelling, money, or retention have been assumed.

| Question for review | Requirements affected | What remains undecided |
| --- | --- | --- |
| Which names count as a match? | [Duplicate names](#sp-005--block-matching-saved-names) | Arabic spelling and spacing rules, which saved customers are compared, and whether unfinished drafts with the same name may coexist |
| How should named corrections target and rename a customer? | [Corrections](#sp-003--apply-only-explicit-corrections) | Recovery when the original name is missing, handling a non-matching name, and identifying the old name while supplying a replacement; pronoun-only corrections are already excluded |
| Which additional financial rules apply? | [Structured details](#sp-002--return-structured-details-and-explicit-issues) and [confirmation](#sp-004--confirm-the-reviewed-version-explicitly) | Allowed total, fractional pounds, overpayment, amount limits, and handling a spoken remaining amount that disagrees with total minus paid; EGP and paid greater than zero are already agreed |
| Who may access drafts, recordings, and saved customers? | [Resumption](#sp-006--resume-durable-unfinished-work) and [duplicate names](#sp-005--block-matching-saved-names) | Whether access is shared or restricted and which people may review or confirm; Notebook Import's no-sign-in rule does not decide speech access |
| What happens when speech cannot be understood or processing fails? | [Submission](#sp-001--submit-one-new-customer-recording) and [failures](#sp-007--expose-failures-without-false-success) | User-facing recovery and retry behavior, supported recording formats, and acceptable recording size/duration |
| What remains available after confirmation? | [Confirmation](#sp-004--confirm-the-reviewed-version-explicitly) and [resumption](#sp-006--resume-durable-unfinished-work) | Whether source audio and correction history remain accessible after saving, and for how long; unfinished-entry retention is already agreed |

These answers block agreement on the affected behavior. Review of this analysis
does not imply that unanswered questions are resolved. Architecture work starts
after Ibrahim reviews the analysis and agrees it is ready to proceed.

### 2.3 Future features

Additional features will receive their own sections and requirement IDs when their product definitions are introduced.

Existing requirement IDs must retain their meaning. Changes to requirements must remain traceable to their product definitions.

## 3. First slice acceptance

**Speech Entry** is the active backend slice. Its proposed acceptance conditions
and unresolved decisions are in [Speech Entry requirements](#22-speech-entry-sp).

**Notebook Import** is deferred. Its earlier acceptance contract is retained below.

The slice is accepted when [IMG-001–IMG-009](#21-notebook-import-img) and [IMG-011](#img-011--use-the-first-slice-without-sign-in) are verified and a user who has not signed in can complete this journey:

**Upload image → Extract proposed text → Review → Approve or correct → Submit → Persist → Retrieve**

Both direct approval and correction-before-approval must work. Rejected, unapproved, and unsubmitted text must not be durably stored. Any user can retrieve any saved first-slice record and its source image. Authorization in [IMG-010](#img-010--protect-notebook-records) is deferred and does not block first-slice acceptance.

Testing evidence must reference the relevant requirement IDs, including failures and outstanding verification gaps.

## 4. Scope boundaries

The following boundaries describe deferred Notebook Import. Speech Entry's
backend boundaries are in [its feature section](#22-speech-entry-sp).

The first slice covers reviewed text, not interpretation of financial records.

Structured customer entries, balance calculations, voice interaction, conversational queries, real financial operations, accounts, sign-in, role-based permissions, and user-based record isolation are outside this slice.

Verification with a simulated extraction service must be identified as such. It does not constitute verification of real image recognition.

## 5. Acceptance details to agree

Speech Entry's unresolved decisions are in [its open questions](#speech-entry-open-questions).
The following details belong to deferred Notebook Import.

The technical engineer must establish these details before claiming the corresponding acceptance criteria are verified:

- Supported image formats and upload limits for [IMG-001](#img-001--upload-notebook-image).
- Representative notebook images, expected transcriptions, and extraction-quality criteria, including empty, partial, and uncertain results, for [IMG-002](#img-002--extract-proposed-text) and [IMG-006](#img-006--handle-uncertain-extraction).
- Handling and retention of source images before submission and after rejection or failure. Saved records must retain access to their source images under [IMG-007](#img-007--persist-approved-text).
