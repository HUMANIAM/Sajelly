# Sajelly — Voice Entry and Review

**Document:** Product definition — first interaction slice  
**Status:** Draft for Product Engineer review  
**Date:** 2026-11-25  
**Basis:** Product Engineer's answers during the System Analyst role-play; aligned with Sajelly's existing product definition.

## 1. Purpose

Enable a workshop owner to enter customer orders and payments by speaking instead of relying on someone else to write them in a notebook.

This first slice focuses on **capturing and reviewing a new spoken entry**, not on storing or retrieving business records.

## 2. Problem

The workshop owner maintains orders and payments in a handwritten notebook. Because writing and searching the notebook require help from others, the owner cannot manage this information independently.

Sajelly should make entering the information natural: the owner speaks, reviews what Sajelly understood, corrects mistakes, and decides whether the entry is accurate.

## 3. Users

- **Primary:** Workshop owner entering orders and payments through speech.
- **Also relevant:** Trusted helpers who may read existing notebook entries aloud, as described in Sajelly's broader product definition.

The user, not Sajelly, reads any handwritten notebook. Image recognition is not part of this slice.

## 4. Intended experience

1. The user opens Sajelly and starts recording a new order or payment entry by speaking naturally in Egyptian Arabic.
2. The user can **Pause**, then **Resume** speaking or **Send** the captured recording. Pausing does not discard the audio.
3. A single entry supports **up to four minutes of recorded speech**.
4. When the recording reaches the limit, Sajelly **pauses**, preserves the recording, and offers **Send** or **Restart**. It does not send automatically.
5. After Send, Sajelly shows that the response is being prepared.
6. When ready, Sajelly presents what it understood as a **clear, human-readable customer ledger note**. The user may tap **Play / Replay** to hear the response.
7. The user can **Correct** mistakes by speaking again and reviewing the revised note, or **Confirm** the reviewed note.
8. Confirmation means the user accepts the accuracy of the note in this interaction. **It does not save a business record.**

## 5. Scope of the first slice

**In**

- Enter one new customer order/payment record through speech.
- Pause, resume, send, and restart recording as applicable.
- Four-minute recording limit, with a user-controlled decision at the limit.
- Visible waiting/processing feedback.
- Readable response, with user-controlled playback and replay.
- Spoken correction and explicit confirmation of the reviewed result.
- Preserve the details the user stated without inventing missing data; corrections should not change unrelated details.

**Out**

- Saving records to a database or other permanent storage.
- Finding, retrieving, or editing previously saved records.
- Customer identity management, accounts, and access permissions.
- Direct recognition of handwriting from photos.
- Automatic submission at the recording limit.

These exclusions apply to **this slice**, not to Sajelly's broader product vision.

## 6. Product principles

- **Independence:** The workshop owner should not need another person to write a new entry.
- **Simplicity:** The interaction should be understandable without technical knowledge.
- **Control:** The user decides when to send, correct, restart, or confirm.
- **Accuracy:** Sajelly must not invent customer or payment information; the user can review and correct what was understood.
- **Clear status:** Waiting and confirmation must not be mistaken for a successfully saved business record.

## 7. Success criteria — user perspective

The first slice is successful when the workshop owner can speak a new order/payment entry, pause and continue if needed, submit it, read or hear what Sajelly understood, correct errors, and confirm the accurate result without another person writing it down. Reaching four minutes must not cause an unwanted submission or loss of the recorded speech.

## 8. Decisions and clarification

| Product question | Product Engineer's answer |
| --- | --- |
| What problem are we solving first? | Enter customer orders and payments through speech rather than handwriting. |
| What does Stop mean? | **Pause**; the user may then Send or Resume. |
| What is the maximum speech duration? | **Four minutes.** |
| What happens at the limit? | Pause and offer **Send** or **Restart**, not automatic submission. |
| Is persistence included? | **No.** This slice only handles new entry and review. |
| What happens after Send? | Wait, receive the response, then **Play, Correct, or Confirm**. |

**Open product detail:** A warning before Restart discards a recording was proposed by the System Analyst, but has not yet been explicitly approved by the Product Engineer.

## 9. Relationship to the existing product definition

This draft narrows Sajelly's broader **Speech Entry** capability for the first slice. It relates to existing product capabilities **SPEECH-001** (describe one customer), **SPEECH-002** (review details), **SPEECH-003** (correct by voice), and the review aspect of **SPEECH-005** (confirm customer details). It does **not** replace the existing capabilities requiring saving, customer identification, or resuming unfinished work.

**Next step:** Product Engineer reviews this proposal and the corresponding change to `Sajelly/docs/product_definition.md` in this PR. The System Analyst finalizes requirements only after product approval.
