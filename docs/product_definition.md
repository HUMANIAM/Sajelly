# Sajelly

**Product Definition**

## 1. Purpose

Help small business owners keep track of their customers, purchases, payments, and outstanding balances through natural conversation, without requiring reading or writing.

Sajelly helps users capture information accurately, correct mistakes, and stay in control of what becomes part of their business records.


## 2. Problem

Many small business owners rely on handwritten notebooks to track customers, purchases, payments, and outstanding balances.

These records can be difficult to maintain, search, correct, and retrieve. Mistakes or missing information can lead to confusion about who owes money and how much.

For business owners who cannot read or write, managing these records often depends on help from others, limiting their ability to manage their business independently.


## 3. Users

Sajelly is designed for small business owners and people who help them manage their business records.

- **Business owner:** Manages customers, purchases, payments, and outstanding balances. May have limited reading, writing, or technology skills and needs a simple way to manage records independently.

- **Trusted helper:** Assists the business owner with recording, reviewing, correcting, and organizing business information, including transferring existing handwritten records.

The business owner and trusted helpers work with the same business information.

**Initial users:** The first business owner is a metal oven workshop owner. Family members will initially help transfer his existing notebook records into Sajelly.


## 4. Product Principles

- **Simplicity and accessibility:** Sajelly should be easy to use, including for people who cannot read or write or have little experience with technology.

- **Natural interaction:** Users should communicate naturally, without needing to follow rigid instructions or understand how the system works. Sajelly should behave like a helpful accountant.

- **Help, don't obstruct:** When information is missing, unclear, or inconsistent, Sajelly should help users resolve it through simple questions. Avoid unnecessary repetition and friction.

- **Human control:** Users review and confirm information before it becomes part of their business records. Sajelly does not make business decisions on their behalf.

- **Accuracy and trust:** Sajelly should never guess uncertain information or present an unsuccessful operation as successful. Users should be able to understand and correct what was recorded.

- **Traceability:** Users should be able to revisit recorded information and understand where it came from and how it changed.

- **Privacy:** Business and customer information should be protected and accessible only to trusted people.


## 5. Capabilities

### Speech Entry

Users can describe a customer, their products, and financial details naturally through speech, one customer at a time.

Sajelly helps users complete missing information, clarify uncertainties, and correct mistakes through conversation. Typing is also available.

Users can review what Sajelly understood and explicitly confirm it before it becomes part of their business records.

#### SPEECH-001 — Describe One Customer

Users can describe a customer and their purchases naturally through speech, including multiple products in a single entry.

#### SPEECH-002 — Review Customer Details

Users can review what Sajelly understood about a customer, their products, payments, and outstanding balance, through speech or visually.

Sajelly helps users identify and correct missing or inconsistent information before saving.

#### SPEECH-003 — Correct by Voice or Typing

Users can correct customer and financial information naturally through speech or typing.

Sajelly understands corrections in the context of the conversation, helps clarify ambiguous instructions, and preserves information the user did not intend to change.

#### SPEECH-004 — Resolve Incomplete or Invalid Details

Users can provide information even when some details are missing or unclear.

Sajelly helps them complete or correct the information through natural conversation, without losing what has already been provided.

#### SPEECH-005 — Confirm Customer Details

Users can review their completed customer details and explicitly confirm them before saving.

Sajelly makes it clear whether the information was saved successfully and helps users review any changes made by someone else before confirming.

#### SPEECH-006 — Identify Customers and Confirm Replacements

Users can find and distinguish customers, even when they share the same name.

Sajelly helps users identify the correct customer, clarify uncertainties, and review existing information before deciding whether to replace it.

#### SPEECH-007 — Resume Unfinished Work

Users can return to unfinished customer entries and continue where they left off, without losing previously provided information or corrections.

Trusted helpers can continue work started by another person.

After confirmation, users can revisit saved customer information, listen to the original recordings, and review previous corrections.


#### First Slice — Voice Entry and Review (Proposed)

**Status:** Pending Product Engineer review. This first slice validates the spoken interaction without storing a business record; the broader Speech Entry capabilities below and above remain future product scope where applicable.

**Problem and goal:** A workshop owner depends on others to write orders and payments in a handwritten notebook and later look up entries. The first experience should let the owner speak a new order or payment entry, review Sajelly's understanding, and correct it independently.

**Included experience:**
- Speak one new customer order/payment entry naturally in Egyptian Arabic, without needing someone else to write it down.
- Pause a recording, resume it without losing the captured speech, or choose Send.
- Record up to **four minutes of spoken audio** for one entry. When this limit is reached, Sajelly pauses and preserves the recording, offering **Send** or **Restart**; it never sends automatically at the limit.
- After sending, see that Sajelly is working while it prepares a response.
- Read the proposed customer ledger note and choose to **Play / Replay** the spoken response.
- Correct mistakes by speaking again, review the revised note without changing unrelated details, and explicitly **Confirm** its accuracy.
- Understand that Confirm means the proposed note is correct for this interaction, **not** that any business record has been saved.

**Excluded from this slice:** Database persistence, retrieval and editing of previously saved records, accounts and access control, customer identity management, and direct reading of handwritten images. A human reads notebook content aloud when needed.

**Success from the user's perspective:** The owner can complete a spoken entry, pause and continue, send it, review and correct Sajelly's response, and confirm the result without writing or needing technical help. The four-minute limit never silently sends or loses the recording.

**Pending product decision:** Whether Restart should display a warning before discarding a recording. Do not treat this suggestion as approved.

**Related broader capabilities:** SPEECH-001, SPEECH-002, SPEECH-003 and the review part of SPEECH-005. Saved records, customer identification and unfinished-work recovery remain part of the broader product definition, not this first slice.

**Review source:** [Voice Entry and Review product draft](../ai_assistant/activities/feature/interaction-layer/product.md). This proposed update is subject to the Product Engineer's approval.


#### Speech Entry — Success Criteria

The Speech Entry experience is successful when the business owner or a trusted helper can complete a customer entry, resolve mistakes, and save it correctly without needing technical assistance.

The experience should remain simple and accessible to users with limited reading, writing, or technology skills.