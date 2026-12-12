# Sajelly — Notebook Import Discovery Handover

**Status:** Deferred — retain for a future slice
**Decision date:** 2026-11-19
**Source:** Product Manager / System Analyst conversation, including hands-on review of two handwritten Arabic notebook photos

## Decision and reason

Notebook Import is **not the next implementation slice**. A hands-on attempt to extract, interpret, and review two real notebook images showed that recognizing visible handwriting is different from reliably interpreting customer/product/financial fields. The review flow took substantial effort. The Product Manager chose to **start with speech-first record entry and confirmation** to get end-to-end product feedback faster. This does **not** cancel Notebook Import or discard the discussions below.

The next active slice is **Speech**. Its product definition and system requirements still need their own clarification. No implementation decision beyond this priority change is implied here.

## Notebook Import — retained product experience

1. Upload or photograph a notebook page; retain the source image.
2. Extract candidate customer information. Present one **named tab per customer** and show the original image for comparison.
3. Use a structured, human-readable editable form rather than raw text alone. Retain raw recognized lines and flag uncertain words or numbers so reviewers can resolve them.
4. Per customer, the reviewer may approve the proposed record directly or correct it before confirming and saving. Errors block saving.
5. Save **each customer independently**; after successful persistence, show a **green check** on that customer's tab. Other customers can remain pending.
6. Retain the record's history from extraction through corrections, review decision, and saved versions, including rejected records.

## Proposed customer fields and validation

- **Name:** required.
- **Product type(s):** required; a customer may have multiple products, recorded together in **one customer record**.
- **Total:** required, whole-number Egyptian pounds, greater than zero.
- **Paid:** required, whole-number Egyptian pounds, greater than zero and no greater than Total.
- **Remain:** `Total - Paid`. If omitted, calculate automatically; if extracted or edited, it must match the calculation. Zero is allowed.
- When mandatory content is unreadable or absent, show the field empty with a specific error and allow manual entry or a new photo. Do not invent a value. Do not save until required errors are resolved and the reviewer confirms.
- One combined Total, Paid, and Remain for the customer, even with multiple products. Keep the representation easy to read and, later, speak aloud.

## Identity and updates

- Within an imported page, duplicate customer names are flagged as a conflict to resolve before saving.
- A name that matches a **previously imported customer** is not enough to establish identity. Ask the reviewer whether it is the same person. If it is a different person, require an additional distinguishing identifier.
- For an existing customer, a later notebook record represents an **update** to the customer data, not an amount automatically added to the current balance.
- Find the existing customer in the digitized notebook; display **old and new field values side by side** and let the reviewer choose the value to keep for **each field**.
- Show the final combined record for confirmation before saving. Preserve earlier versions. Display a green check **only after the save succeeds**.
- Do not implement deletion in the current development version.

## Review states, search, and exit behavior

- Preserve **Pending**, **Approved**, and **Rejected** records. Rejection is final: rejected records remain read-only with source image and extracted information. To try again, start a new import (and possibly retake the photo).
- Pending proposals remain available after closing and reopening the application.
- Search by typing part of a customer name; show matching candidates. Filters: **Pending**, **Approved**, **Rejected**. When no match exists, show **“No customers found.”** Do not add a create-customer action to an empty search result.
- If a reviewer navigates away with unsaved field edits, warn them; on confirmation, discard only those unsaved edits and keep the original pending proposal. They can stay to continue editing.

## Concrete trial from the conversation — user-corrected example

This is a **user-supplied correction during a trial**, not an OCR accuracy result and **not persisted**:

| Field | Value |
| --- | --- |
| Name | علي أبو سلام |
| Products | فرن ١٠٠ × ٨٠؛ فرن ٧٠ × ٦٠؛ عجانة؛ شواية |
| Total | ٣٠٬٠٠٠ جنيه |
| Paid | ٦٬٠٠٠ جنيه |
| Remain | ٢٤٬٠٠٠ جنيه |

The trial exposed a key distinction: visible handwriting may be transcribed without establishing whether a number is a size, a quantity, a payment, or a balance. Do not silently map ambiguous figures into financial fields.

## Questions to settle only when Notebook Import resumes

- How should a reviewer resolve duplicate names discovered **within the same page** (same customer written twice vs two people with similar names)? The agreed rule is to block until resolved, but the precise resolution interaction was not defined.
- How should each product be represented inside one customer record so it remains readable and suitable for speech later?
- How should the system handle a newly extracted customer section it missed entirely? The interviewer asked, but this behavior was not decided.
- What exact controls distinguish a direct approval from correction-and-submission? Avoid inventing an extra approval state unless needed.

## System Analyst learning — reusable role rule

**Try the product as an ordinary user before multiplying questions.** Use realistic input, attempt the actual task, and show the Product Manager what works, what is confusing, and what is missing. Ask only questions that help the Product Manager understand the client's experience and make a decision. Stop when the goal of the session is achieved; do not continue interviewing indefinitely.

## Scope of this note

This document **preserves discoveries and provisional product decisions** so they are not lost. It is **not an instruction to implement Notebook Import now** and does not replace the Product Definition or approved System Requirements. Revisit details with the Product Manager when this feature becomes active again.
