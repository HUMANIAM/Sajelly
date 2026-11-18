# Sajelly — Notebook Import
**System Requirements | First Slice**

## 1. Purpose

Define the behavior Sajelly must provide to import a notebook image, extract text, allow human review, and persist and retrieve the approved result.

## 2. Functional requirements

| ID | Requirement |
|---|---|
| IMG-001 | The user shall be able to upload a notebook image for text extraction. |
| IMG-002 | Sajelly shall extract text from the image and present it as a proposal, not an approved record. |
| IMG-003 | The reviewer shall be able to view the original image and proposed text to compare them. |
| IMG-004 | The reviewer shall be able to correct the proposed text before approving it. |
| IMG-005 | The reviewer shall be able to approve or reject the proposed text. Rejected or unapproved text shall not be saved as an approved record. |
| IMG-006 | When extraction is incomplete or uncertain, Sajelly shall make this visible rather than invent missing content. |
| IMG-007 | After approval and submission, Sajelly shall persist exactly the text the reviewer approved, with a reference to its source image. |
| IMG-008 | The user shall be able to retrieve the saved text, including after reopening the application. |
| IMG-009 | Sajelly shall communicate whether saving succeeded or failed, without reporting unsuccessful saves as successful. |
| IMG-010 | Only authorized users shall be able to access notebook images, review proposals, approve them, and retrieve saved records. |

## 3. Scope

**Included:** Image import, text extraction, review, correction, approval or rejection, persistence, and retrieval.

**Excluded:** Financial entry interpretation, customer registration, balance calculation, voice interaction, and conversational queries.

## 4. Acceptance

The slice is complete when tests demonstrate that:

- Approved text is saved and can be retrieved unchanged.
- Corrected text is saved instead of the original proposal.
- Rejected or unapproved proposals do not become approved records.
- Saved text remains connected to its source image.
- Uncertain extraction and failed operations are communicated.
- Unauthorized access to records and review operations is prevented.