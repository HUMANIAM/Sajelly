# Sajelly

**Product Definition**

## 1. Purpose

Bring existing handwritten notebook records into a digital system without treating AI-extracted text as trusted information.

## 2. Problem

Small businesses keep customer records in handwritten notebooks. Reading, searching, correcting, and preserving these records can be slow and error-prone.

Digitisation should reduce this effort without compromising accuracy or human control.

## 3. Users

- **Image contributor:** Photographs or uploads notebook pages.
- **Import reviewer:** Compares extracted text with the original image, corrects mistakes, and decides what to save.

One person may perform both roles.

## 4. Product principles

- **Human control:** No extracted text becomes an accepted record without approval.
- **No guessing:** Unreadable or uncertain content must be visible.
- **Traceability:** Preserve the connection between saved text and its source image.
- **Correctability:** Allow users to correct extraction errors before submission.
- **Privacy:** Protect notebook images and extracted information. The first slice uses shared access; authentication and access restrictions are deferred.

## 5. Features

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

Import image → Extract text → Propose → Review → Approve or correct → Submit → Persist → Retrieve.

This slice focuses on **reviewed text**, not yet on structured customer transactions, balance calculations, voice interaction, or conversational queries.

Any user can complete the workflow without an account, sign-in, or assigned role. Saved notebook records and their source images are shared: any user can access any first-slice record. Approval and submission still determine which text is saved.

![Notebook Import sequence: upload, extraction, conditional review and saving, and retrieval](diagrams/notebook-import.svg)

[PlantUML source](diagrams/notebook-import.puml)

#### Success Criteria

A user can digitize a notebook image, review and correct the extracted text, save it, and retrieve exactly what was approved.
