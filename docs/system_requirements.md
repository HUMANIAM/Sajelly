# Sajelly — System Requirements

**Status:** Proposed

**Current feature:** Notebook Import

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

### 2.2 Future features

Additional features will receive their own sections and requirement IDs when their product definitions are introduced.

Existing requirement IDs must retain their meaning. Changes to requirements must remain traceable to their product definitions.

## 3. First slice acceptance

**Notebook Import** is the first implementation slice.

The slice is accepted when [IMG-001–IMG-009](#21-notebook-import-img) and [IMG-011](#img-011--use-the-first-slice-without-sign-in) are verified and a user who has not signed in can complete this journey:

**Upload image → Extract proposed text → Review → Approve or correct → Submit → Persist → Retrieve**

Both direct approval and correction-before-approval must work. Rejected, unapproved, and unsubmitted text must not be durably stored. Any user can retrieve any saved first-slice record and its source image. Authorization in [IMG-010](#img-010--protect-notebook-records) is deferred and does not block first-slice acceptance.

Testing evidence must reference the relevant requirement IDs, including failures and outstanding verification gaps.

## 4. Scope boundaries

The first slice covers reviewed text, not interpretation of financial records.

Structured customer entries, balance calculations, voice interaction, conversational queries, real financial operations, accounts, sign-in, role-based permissions, and user-based record isolation are outside this slice.

Verification with a simulated extraction service must be identified as such. It does not constitute verification of real image recognition.

## 5. Acceptance details to agree

The technical engineer must establish these details before claiming the corresponding acceptance criteria are verified:

- Supported image formats and upload limits for [IMG-001](#img-001--upload-notebook-image).
- Representative notebook images, expected transcriptions, and extraction-quality criteria, including empty, partial, and uncertain results, for [IMG-002](#img-002--extract-proposed-text) and [IMG-006](#img-006--handle-uncertain-extraction).
- Handling and retention of source images before submission and after rejection or failure. Saved records must retain access to their source images under [IMG-007](#img-007--persist-approved-text).
