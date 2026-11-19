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
- **Privacy:** Protect notebook images and extracted information.

## 5. Features

### Notebook Import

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

```mermaid
flowchart TB
    accTitle: Notebook Import — actors and reviewed text
    accDescr: The contributor uploads an image. Sajelly requests extraction from an external service and proposes text. The reviewer compares it with the original, corrects and reviews again, approves and submits, or rejects without saving text. Sajelly persists submitted approved text with its source-image reference for later retrieval.

    contributor(["👤 Image contributor<br/>Import image"])
    extraction(["☁️ External extraction service<br/>Extract text"])
    proposal["Sajelly<br/>Propose text"]
    review{"👤 Import reviewer<br/>Review against original"}
    correction["👤 Import reviewer<br/>Correct text"]
    submission["👤 Import reviewer<br/>Submit approved text"]
    rejected(["No text saved"])
    persist["Sajelly<br/>Persist approved text"]
    records[("Saved records<br/>Approved text + source-image reference")]
    retrieval(["👤 User<br/>Retrieve saved text"])

    contributor -->|Sajelly requests extraction| extraction
    extraction --> proposal
    proposal --> review
    review -->|Correct| correction
    correction --> review
    review -->|Approve| submission
    review -->|Reject| rejected
    submission --> persist
    persist --> records
    records --> retrieval
```

#### Success Criteria

A user can digitize a notebook image, review and correct the extracted text, save it, and retrieve exactly what was approved.
