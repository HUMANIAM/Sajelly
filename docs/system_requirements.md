# Sajelly — System Requirements

**Status:** In review.

**Current feature:** Speech Entry. Notebook Import is deferred.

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
**Status:** In review.

**Scope:** Backend support for customer identification, one customer per initial
recording, structured proposals, typed and spoken corrections, unfinished drafts,
explicit confirmation, and explicitly confirmed replacement of a selected saved
entry. Multiple customers in one recording, notebook processing, voice
confirmation, user accounts, passwords, and role-based permissions are excluded.
The supplied [recordings and expected outputs](../product-backlog/data/voice_entry/audio_transcript.json)
are acceptance references, not demonstrated recognition results.

#### SP-001 — Submit one new customer recording

**Product reference:** [One customer](product_definition.md#speech-001--describe-one-new-customer).

Sajelly shall accept a WebM recording captured through Sajelly, up to three
minutes and 25 MB, describing one customer and one or more products. Audio
interpretation produces proposed details; it never confirms a saved record.

**Acceptance conditions**

- **Given** a supplied recording describing one customer with one product, **when** Sajelly extracts customer details, **then** the name, single product, total, paid, remaining, and currency match the expected output.
- **Given** a supplied recording describing one customer with multiple products, **when** Sajelly extracts customer details, **then** all products remain together in that customer's draft and the name, products, total, paid, remaining, and currency match the expected output.
- **Given** unsupported media, a recording longer than three minutes, or a file larger than 25 MB, **when** submission is attempted, **then** it is rejected with a clear reason and no success claim.
- **Given** a complete proposal, **when** no explicit confirmation has occurred, **then** it remains an unfinished draft.

#### SP-002 — Return structured details and explicit issues

**Product reference:** [Structured details](product_definition.md#speech-002--review-structured-customer-details) and [incomplete details](product_definition.md#speech-004--resolve-incomplete-or-invalid-details).

Sajelly shall return first name, second name, optional middle name, optional
`identifying_note`, products, total, paid, calculated remaining, EGP currency,
and specific unresolved issues. First and second names, at least one product,
total, and initial payment (عربون) are mandatory. Names and identifying notes
are not unique identifiers; [customer identification](#sp-005--identify-customers-and-confirm-replacements)
controls record association.

All financial amounts shall be whole pounds, with a maximum of 100,000 EGP.
Total and paid shall be greater than zero; paid shall not exceed total. Remaining
shall always equal total minus paid. Invalid amounts or disagreement between
spoken and calculated remaining require a short clarification question. Sajelly
shall not guess, silently adjust values, or save unresolved details.

**Acceptance conditions**

- **Given** missing first name, second name, product, total, or initial payment, **when** saving is attempted, **then** it is blocked and the missing information is identified. Middle name and identifying note may be absent.
- **Given** partial or uncertain extraction, **when** the proposal is returned, **then** known details are preserved and only missing or unclear information is requested.
- **Given** fractional amounts, a non-EGP currency, non-positive total or paid, paid exceeding total, or an amount over 100,000 EGP, **when** validation runs, **then** saving is blocked and clarification is requested.
- **Given** total 15,000 and paid 3,000 but spoken remaining 13,000, **when** Sajelly checks the amounts, **then** it calculates 12,000 and asks which amount to review without silently changing the user's financial values.
- **Given** total and paid both 100,000 EGP, **when** the other required details are complete and valid, **then** the financial rules allow confirmation with zero remaining.

#### SP-003 — Apply only explicit corrections

**Product reference:** [Voice or typing](product_definition.md#speech-003--correct-by-voice-or-typing).

Sajelly shall accept typed and spoken corrections using the active conversation,
current draft, or user-supplied information to identify the intended customer.
Selecting or resuming a specific draft in a new session establishes that
customer as the active context; the user can continue without repeating the name.
An unambiguous reference, including a pronoun, does not require repeating the
name. Unclear targeting requires a short, natural clarification question rather
than guessing. Change only stated fields and dependent balance calculations.
A name correction preserves `customer_id`; recheck identification and business
invariants before saving. Do not repeat questions already answered.

**Acceptance conditions**

- **Given** طارق حسين is the unambiguous active customer, **when** the user says he paid 4,000 instead of 3,000, **then** paid becomes 4,000 and remaining becomes 11,000 while products and total remain unchanged.
- **Given** a new session, **when** an authorized user selects or resumes a specific draft and makes an unambiguous correction, **then** Sajelly continues with that draft's customer identity without asking the user to repeat the customer's name.
- **Given** no unambiguous customer context, **when** a correction uses a pronoun, **then** customer fields remain unchanged and Sajelly asks which customer is intended.
- **Given** طارق حسين is active, **when** the user says “لا، محمد أحمد دفع ٤ آلاف” and the intended action is unclear, **then** Sajelly asks whether this renames the active customer or refers to another customer before applying changes.
- **Given** a confirmed rename of the intended customer, **when** the correction is applied, **then** customer identity and record associations are preserved.
- **Given** a typed correction changes one field, **when** it is applied, **then** unstated fields are preserved except dependent remaining calculation. Clearing a mandatory field blocks saving; an empty correction does not claim an update.

#### SP-004 — Confirm the reviewed version explicitly

**Product reference:** [Green button](product_definition.md#speech-005--confirm-with-the-green-button).

Sajelly shall save complete, valid details only through the explicit confirmation
action. Audio transcription, extraction, correction, and draft storage never
confirm a record. The saved ledger record is the single source of business truth.
For a selected existing entry, the user must receive its saved details and
explicitly choose overwrite or cancel. Every replacement rechecks required
fields, customer identity, and financial invariants; it preserves the history
required by [resumption and retention](#sp-006--resume-durable-unfinished-work).

The owner may have the same entry open on multiple devices or in multiple tabs.
If saved details have changed since the owner reviewed them, Sajelly shall
explain that the entry changed and return the latest saved details before
accepting replacement. The owner must review those details and explicitly
choose overwrite or cancel again. A stale confirmation shall not silently
replace an intervening saved change; this rule applies again if the entry
changes before the renewed confirmation.

**Acceptance conditions**

- **Given** a valid reviewed entry, **when** explicit confirmation succeeds, **then** exactly the confirmed details become the authoritative saved record and success is returned only after saving is confirmed.
- **Given** a recording says “save it,” **when** it is transcribed or interpreted, **then** it does not invoke the explicit confirmation action and no record is saved.
- **Given** a selected saved entry, **when** replacement is requested, **then** its existing details are returned for review; cancellation leaves them unchanged and explicit overwrite saves only complete, valid replacement details.
- **Given** the first confirmation has persisted, **when** a subsequent replacement is explicitly confirmed after reviewing the latest saved details, **then** replacement follows the same identification and financial validation rules.
- **Given** an owner has the same entry open on two devices or tabs, **when** they access either view, **then** both are supported under the same ownership rules.
- **Given** one view saves a change, **when** the owner submits a confirmation from another view based on older details, **then** Sajelly does not overwrite immediately; it explains the change, returns the latest saved details, and asks for overwrite or cancel again.
- **Given** the latest saved details have been returned for renewed review, **when** the owner cancels, **then** no replacement occurs; when they explicitly confirm overwrite of those still-current details, only the complete, valid replacement is saved.
- **Given** saving succeeded but its response was lost, **when** the same confirmation is retried, **then** the saved ledger result is returned without a second customer or financial write. A retry is not a new overwrite instruction.

<a id="sp-005--block-matching-saved-names"></a>

#### SP-005 — Identify customers and confirm replacements

**Product reference:** [Customer identity and replacement](product_definition.md#speech-006--identify-customers-and-confirm-replacements).

Sajelly shall associate customer and financial records with a unique internal
`customer_id`, not a unique name or identifying note. Within the owner's records,
the combination of first name, optional middle name, second/last name, and
optional identifying note shall distinguish customers. Distinct customers may
have identical names when their complete identifying information differs.
Sajelly shall not create another customer with identical identifying information.
For an existing match, return the saved customer and ask whether the owner
intends to update that customer or supply additional identifying information for
a different customer. Do not merge identities or overwrite without confirmation.
Customer search, selection, and confirmation responses
shall include the identifying note when present, including occupation, location,
nickname, or relationship. Search only customer records owned by the requesting
user; other users' records must not appear in matches. Multiple matches require
clarification before record association; a name match alone does not authorize
an overwrite.

**Acceptance conditions**

- **Given** two customers with identical names but different complete identifying information, **when** they are saved, **then** they retain distinct identities and financial records.
- **Given** an existing customer with the same first name, middle name if supplied, second/last name, and identifying note if supplied, **when** another customer with identical information is submitted, **then** no duplicate is created; the existing customer is returned and Sajelly asks whether to update it or supply additional identifying information for a different customer.
- **Given** that clarification, **when** the owner identifies a different customer with distinguishing information, **then** a separate customer may be created; updating the existing customer still requires explicit replacement confirmation.
- **Given** multiple matching customers, **when** the backend returns matches, **then** available identifying notes are included and the user must identify the intended customer before any financial association.
- **Given** an identified existing customer, **when** the user chooses overwrite after reviewing existing details, **then** the replacement retains that customer's identity; cancellation changes nothing.
- **Given** another person with the same name, **when** the user identifies them as a distinct customer, **then** the name match does not merge or overwrite an existing customer's data.

#### SP-006 — Resume durable unfinished work

**Product reference:** [Resumption and retained evidence](product_definition.md#speech-007--resume-unfinished-entries).

Sajelly shall preserve the latest state of each unfinished draft, recordings,
corrections, and unresolved issues across client closures, backend restarts,
and the owner's authorized sessions. Individual edits shall not appear as
separate unfinished drafts. Only the owner may view or resume an entry.

After confirmation, retain the authoritative confirmed details, original and
correction recordings, and correction history. Only the owner may retrieve
them, including after restarts. For the MVP, recordings and correction history
are retained indefinitely without automatic expiration. Confirmation does not
erase or overwrite source recordings or correction history; configurable
retention and deletion are future scope.

**Acceptance conditions**

- **Given** a draft with several edits, **when** its authorized owner resumes after a restart, **then** one unfinished entry exposes the latest details, unresolved issues, recordings, and correction history.
- **Given** a confirmed draft, **when** its owner retrieves unfinished entries, **then** it is absent from that list.
- **Given** a confirmed customer entry, **when** its authorized owner retrieves it after client or backend restart, **then** confirmed details, source audio, and correction history remain available to that owner.
- **Given** a replacement is saved, **when** its history is reviewed, **then** earlier source recordings and corrections have not been erased by that replacement.

#### SP-007 — Expose failures without false success

**Product reference:** [Review](product_definition.md#speech-002--review-structured-customer-details), [resolve issues](product_definition.md#speech-004--resolve-incomplete-or-invalid-details), and [confirmation](product_definition.md#speech-005--confirm-with-the-green-button).

Sajelly shall preserve known information and use short, natural questions to
recover from unclear speech. Explain technical failures in simple language.
Successfully uploaded recordings survive interpretation failure and can be
retried; a failed upload can be retried with the same recording while it remains
available. Retrying a submission must not create duplicate drafts. Never report
success when extraction or saving has failed, or save incomplete or unconfirmed
customer records.

**Acceptance conditions**

- **Given** partly understood speech, **when** clarification is needed, **then** known fields remain and only missing or unclear details are requested.
- **Given** speech cannot be understood, **when** the result is returned, **then** the user is asked to repeat it without fabricated information.
- **Given** extraction fails after a successful upload, **when** the user retries, **then** the original recording and acknowledged draft remain available and no duplicate draft is created.
- **Given** upload failed and the recording is still available, **when** the user retries the upload, **then** they need not record it again.
- **Given** saving fails, **when** the outcome is reported, **then** no partially saved customer or success claim remains. An uncertain outcome is reported as unconfirmed.

<a id="sp-008--restrict-and-trace-shared-access"></a>

#### SP-008 — Restrict access to the entry owner

**Product reference:** [Privacy](product_definition.md#4-product-principles) and [owner-only drafts](product_definition.md#speech-007--resume-unfinished-entries).

Sajelly shall validate a unique individual access key for each trusted user
before allowing access to speech drafts, recordings, correction history, or
saved customer entries. Each entry belongs to one user: its creator. Only that
owner may view, review, correct, confirm, overwrite, or resume the entry and
access its recordings, correction history, unresolved issues, and saved details.
A valid key does not grant access to another user's entries. Changes and
confirmations shall be traceable to the individual key used. Keys are
individually revocable. Accounts, passwords, and role-based permissions are
outside the MVP.

**Acceptance conditions**

- **Given** a missing, invalid, or revoked key, **when** protected data or an action is requested, **then** access is denied without exposing records or making changes.
- **Given** an owner with a valid key, **when** they request their own draft, recording, history, or saved entry, **then** access is allowed subject to the relevant action's validation rules.
- **Given** another user with a valid key, **when** they request any of those resources or attempt to change or confirm the entry, **then** access is denied without exposing its data or changing it.
- **Given** two authorized users, **when** either searches customers or lists drafts or saved entries, **then** only that user's own records are returned.
- **Given** an authorized correction or confirmation, **when** it is recorded, **then** it is traceable to the individual key used.
- **Given** one key is revoked, **when** it is used again, **then** access fails while other valid keys remain usable.

#### Speech Entry open questions

None outstanding from this review. The agreed behavior is recorded in
[recording acceptance](#sp-001--submit-one-new-customer-recording),
[correction context](#sp-003--apply-only-explicit-corrections),
[confirmation](#sp-004--confirm-the-reviewed-version-explicitly), and
[owner-only access](#sp-008--restrict-access-to-the-entry-owner).

### 2.3 Future features

Additional features will receive their own sections and requirement IDs when their product definitions are introduced.

Existing requirement IDs must retain their meaning. Changes to requirements must remain traceable to their product definitions.

## 3. First slice acceptance

**Speech Entry** is the active backend slice. Its acceptance conditions
are in [Speech Entry requirements](#22-speech-entry-sp).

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

Speech Entry's review question status is recorded in [its question section](#speech-entry-open-questions).
The following details belong to deferred Notebook Import.

The technical engineer must establish these details before claiming the corresponding acceptance criteria are verified:

- Supported image formats and upload limits for [IMG-001](#img-001--upload-notebook-image).
- Representative notebook images, expected transcriptions, and extraction-quality criteria, including empty, partial, and uncertain results, for [IMG-002](#img-002--extract-proposed-text) and [IMG-006](#img-006--handle-uncertain-extraction).
- Handling and retention of source images before submission and after rejection or failure. Saved records must retain access to their source images under [IMG-007](#img-007--persist-approved-text).
