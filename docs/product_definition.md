# Sajelly

**Product Definition**

## 1. Purpose

Help small businesses record customer information through speech, review the
proposed details, and confirm what becomes a saved record. Preserve Notebook
Import as a future way to bring handwritten records into the same product.

## 2. Problem

Small businesses need a simple way to capture customer names, products, and
financial details. Existing handwritten notebooks can be slow and error-prone
to read, search, correct, and preserve.

Speech-first entry should make it easier to try the complete recording and
confirmation experience without compromising accuracy or human control.

## 3. Users

- **Speech contributor:** Describes one new customer and their products and
  financial details in a recording.
- **Entry reviewer:** Reviews the proposed customer details, corrects them by
  voice or typing, and confirms what to save.
- **Image contributor:** Photographs or uploads notebook pages.
- **Import reviewer:** Compares extracted text with the original image, corrects mistakes, and decides what to save.

One person may contribute and review the same entry. The image-related roles
belong to the deferred Notebook Import feature.

## 4. Product principles

- **Human control:** Proposed details become an accepted record only after
  explicit confirmation. Retaining an unfinished draft does not confirm it.
- **No guessing:** Missing or uncertain content must be visible.
- **Traceability:** Preserve the connection between saved notebook text and its
  source image. Keep unfinished speech entries linked to their recordings and
  corrections.
- **Correctability:** Allow users to correct proposed details before saving.
- **Privacy:** Protect source recordings, notebook images, and customer
  information. Speech access uses individually revocable keys for trusted users.
  Each speech entry and its associated data are private to its owner.
  Notebook Import's earlier scope is retained below.

## 5. Features

### Speech Entry

**Status:** In review.

The user describes a customer aloud, reviews the proposed details in an
editable form, corrects them when needed, and confirms with a green button.
The current engineering activity delivers backend support for this experience;
building the form and button is outside that activity.

#### SPEECH-001 — Describe one new customer

Each initial recording describes exactly one customer. A customer may have
several products, kept together in one customer record. First and second names
are mandatory; middle name and an identifying note are optional. Distinct
customers may share the same name. Replacing a selected saved customer's details
requires showing the existing details and explicitly confirming the replacement.

##### Customer Identification and Uniqueness

Each initial recording describes exactly one customer. A customer may have several products, kept together in one customer record.

First and second names are mandatory. Middle name and identifying note are optional.

**Customer uniqueness** is determined by the combination of:

- First name
- Middle name (if provided)
- Second/last name
- Identifying note (if provided)

Two customers may share the same name, provided their complete identifying information differs.

Sajelly shall not create two customers with identical identifying information. When a match is found, Sajelly shall present the existing customer and ask whether the user intends to update that customer or provide additional identifying information for a different customer.

Replacing a saved customer's details requires showing the existing details and explicitly confirming the replacement.

#### SPEECH-002 — Review structured customer details

Present the customer's name, products, total, paid amount, remaining balance,
and currency as editable customer details. Name, at least one product, total,
and paid amount are required. Use whole Egyptian pounds only, with amounts no
greater than 100,000 EGP. Total and the initial payment must be positive; paid
must not exceed total. Calculate remaining as total minus paid. Ask a short
clarification question for invalid or conflicting amounts; never guess or
silently adjust them.

#### SPEECH-003 — Correct by voice or typing

Voice is the default way to correct a proposal; typing is also available.
Use the active conversation, current draft, or information supplied by the user
to identify the customer. Accept pronouns when the intended customer is clear;
ask a short question when a reference or changed name is ambiguous. A rename
preserves customer identity. Update only stated fields and dependent balance
calculations. Ask only for information necessary to proceed safely.

For example, a correction stating that طارق حسين paid 4,000 instead of 3,000
changes the paid amount and remaining balance while preserving the products
and total.

#### SPEECH-004 — Resolve incomplete or invalid details

Return a partial proposal when required details are missing or unclear. Flag
what needs clarification and let the user complete it by voice or typing.
Do not invent missing values. Block saving until required details are resolved.
Paid must be greater than zero; a customer who has paid nothing cannot be
saved in this slice.

#### SPEECH-005 — Confirm with the green button

Save the reviewed customer record only when the user confirms through the
green button. Voice does not confirm or save a record. Save the details the
user reviewed, and report success only after saving succeeds.

The owner can use the same entry on multiple devices or tabs. If another view
has saved changes since the owner reviewed the entry, show the latest saved
details and explain that it changed. Ask the owner to review and choose overwrite
or cancel again before replacing anything. A retry of the same successful save
does not create another write.

<a id="speech-006--block-an-existing-customer-name"></a>

#### SPEECH-006 — Identify customers and confirm replacements

Keep distinct customers independent even when their names are identical. Offer
an optional identifying note, such as occupation, location, or nickname, when
searching, selecting, and confirming a customer. Ask the user to clarify multiple
matches; never associate a financial record by name alone. Use a unique internal
customer identity for associations. When replacing an existing customer's entry,
show the saved details and let the user explicitly choose overwrite or cancel.

#### SPEECH-007 — Resume unfinished entries

Keep unfinished entries, their recordings, and their corrections available
after the user closes and reopens the application. An unfinished entry remains
a draft until the user resolves blocking issues and confirms it. Resume its
latest state rather than presenting every edit as a separate unfinished entry.
Only the entry's owner may view, review, correct, resume, or confirm it. Customer
searches and entry lists contain only that user's records; associated recordings
and correction history are also restricted to the owner.
Recordings, correction history, and confirmed details remain available after
confirmation and across restarts, indefinitely for the MVP. Confirmed drafts
leave the unfinished list; saving does not erase source recordings or history.

Speech recordings are captured through Sajelly as WebM, up to three minutes and
25 MB. Preserve known details after unclear speech; ask only for missing details
or a repeat when nothing is understood. Preserve uploaded recordings after
processing failure and allow retry without duplicate drafts. Trace changes and
confirmations to the individual access key used. Accounts, passwords, and roles
are deferred.

#### Success criteria

A user can provide one of the [four supplied recordings and expected customer
records](../product-backlog/data/voice_entry/audio_transcript.json), review the
proposed details, correct them, resume an unfinished entry, and confirm a valid
customer. Missing details, invalid payments, ambiguous identity, or unconfirmed
replacement prevent saving. The examples are acceptance references; speech recognition
accuracy has not yet been demonstrated.

The [speech backend intent](../ai_assistant/activities/feature/speech-entry/intent.md)
records the agreed scope and review clarifications. Notebook
Import's detailed rules do not automatically become speech requirements.

### Notebook Import

**Status:** Deferred — future product slice.

Notebook Import remains part of Sajelly's product vision, but is no longer the first implementation slice.

Experiments with real handwritten notebook images showed that extracting text and interpreting financial records require careful human review.

The feature's agreed behavior, validation rules, review experience, customer identity handling, corrections, and record history are preserved for future development.

**Decision:** Prioritize Speech Interaction to validate a simpler, voice-first way of recording and confirming customer information.

Notebook Import will be revisited later. No OCR implementation is required now.

#### Intended experience

1. The user uploads a notebook image.
2. Sajelly extracts and proposes text.
3. The user reviews the proposal against the original image.
4. The user approves, corrects, or rejects the proposal.
5. Sajelly persists the submitted, approved text.
6. The user can retrieve the saved text.

#### First slice scope

This is the previously defined Notebook Import scope. Speech Entry is now the
next active slice.

Import image → Extract text → Propose → Review → Approve or correct → Submit → Persist → Retrieve.

This slice focuses on **reviewed text**, not yet on structured customer transactions, balance calculations, voice interaction, or conversational queries.

Any user can complete the workflow without an account, sign-in, or assigned role. Saved notebook records and their source images are shared: any user can access any first-slice record. Approval and submission still determine which text is saved.

![Notebook Import sequence: upload, extraction, conditional review and saving, and retrieval](diagrams/notebook-import.svg)

[PlantUML source](diagrams/notebook-import.puml)

#### Success Criteria

A user can digitize a notebook image, review and correct the extracted text, save it, and retrieve exactly what was approved.
