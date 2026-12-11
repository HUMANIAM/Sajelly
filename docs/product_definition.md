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


### Privacy and user agreement

Before using Sajelly with real customer data, users must be presented with a clear, accessible, versioned user agreement and privacy notice and explicitly accept the agreement. Provide spoken Egyptian Arabic as well as readable text. Declining must prevent recording or processing real customer data. A material change requires renewed acceptance; record the accepted version and time for each user. Acceptance of terms is not a blanket legal basis for processing other people's information.

For the current Speech Model design, **OpenAI API** is the external provider. Recordings, relevant customer and financial details, previous replies and text to be spoken may be sent to it to perform speech understanding and generation. Disclose the purpose, recipients, retention, transfers, rights and contact details accurately before use. Protect access, minimize what is sent and retained, and never put actual customer data in development fixtures or ordinary logs.

The agreement gate is configurable for development and testing with synthetic data only. It is enabled by default and cannot be bypassed in a real-data deployment. No real-data use until the agreement, lawful processing basis and provider safeguards have been verified.

**Compliance references (applicability to be confirmed before release):**

- [Egypt Personal Data Protection Law No. 151 of 2020 and Executive Regulations No. 816 of 2025](https://pdpc.gov.eg/en/laws-regulations) — confirm controller/processor roles, handling of financial information, permits, cross-border transfers, security and data subject rights with Egyptian counsel.
- [EU GDPR (Regulation 2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) — assess territorial scope (Art. 3), lawful basis, transparency, security, processor contracts and international transfers (Arts. 5–6, 12–14, 28, 32, 44–49).
- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data) and [Data Processing Addendum](https://openai.com/policies/data-processing-addendum/) — API data is not used for training by default; standard abuse-monitoring retention can be up to 30 days, and Chat Completions audio output state is retained for one hour. Verify actual account settings, endpoint, retention, contractual terms and transfer safeguards; do not claim zero retention or product compliance from provider documentation alone.

This is a product requirement and release gate, not a finalized legal agreement or certification. Establish applicable financial record-retention duties and any additional sector rules for the actual operator and deployment; Sajelly is a bookkeeping tool, not a payment processor in this slice.

## 5. Capabilities

### Speech Entry

**Proposed delivery slice:** [Voice Entry and Review — scoped product IDs and first-slice decisions](../ai_assistant/activities/feature/interaction-layer/product.md). The product capabilities below remain authoritative.

Users can describe a customer, their products, and financial details naturally through speech, one customer at a time.

Speech recordings support up to **three minutes (180 seconds) of captured audio** and up to **2 MB**. Pauses do not count toward the duration; [VOICE-005](requirements/voice_interaction.md#voice-005--record-customer-information) owns the detailed recording behavior.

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


#### Speech Entry — Success Criteria

The Speech Entry experience is successful when the business owner or a trusted helper can complete a customer entry, resolve mistakes, and save it correctly without needing technical assistance.

The experience should remain simple and accessible to users with limited reading, writing, or technology skills.