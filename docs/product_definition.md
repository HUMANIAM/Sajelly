# Sajelly

## 🎯 1. Purpose

Sajelly helps small business owners keep track of their customers, purchases, payments, and what’s still owed through natural conversation, without requiring reading or writing.

Only the details you confirm become part of your business records.

## 🧱 2. Problem

Small business owners who can’t read or write often need someone else to update their financial records, find an entry, or correct a mistake. Switching from a handwritten notebook to a digital form still leaves them needing help.

With Sajelly, they can do this themselves by speaking.

## 👥 3. Users

- **Business owners** own their financial records. They can use Sajelly by voice if they can’t read or write, or if they prefer speaking.
- **Trusted helpers** are people the owner chooses, such as a family member, to help manage those records in the same app.

<a name="product-expectations"></a>

## 🧭 4. What you can expect from Sajelly

- 🌱 **Easy to use.** You can use Sajelly even if you can’t read or write, or if you’re new to using apps.
- 🗣️ **Speak naturally.** Talk to Sajelly in your own words, as you would with a helpful accounting assistant.
- 💬 **Help when you need it.** If a detail is missing or unclear, Sajelly asks a simple question and keeps track of what you’ve already said.
- ✅ **You decide.** Only the details you confirm become part of your business records.
- 🎯 **Records you can trust.** You can check and correct what Sajelly understood. If a save fails, Sajelly tells you.
- 🕰️ **A history you can follow.** You can revisit a record to see where it came from and what changed.
- 🔒 **Privacy.** Sajelly protects your information and your customers’ information from the moment you speak. You choose who can help manage your records.

<a name="privacy-and-user-agreement"></a>

### 📜 Privacy and user agreement

Before you begin, read the agreement or listen to it. Ask questions in your own words, and Sajelly will explain in plain language. You can ask follow-up questions until you feel ready to decide.

Asking a question doesn’t mean you agree. You choose whether to accept. You can start using Sajelly once you accept the agreement.

**Privacy references.** [Egyptian Personal Data Protection Law No. 151 of 2020](https://pdpc.gov.eg/) · [EU General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)

## 🧩 5. Capabilities

<a name="customer-entry"></a>

### 🧾 Customer entry

Describe one customer’s purchases and payments, then check the details before adding them to your business records.

| Reference | Capability | What you can do |
|---|---|---|
| <a name="entry-001"></a>`ENTRY-001` | 🎙️ Start a draft | Tell Sajelly what one customer bought, naming one or more products. |
| <a name="entry-002"></a>`ENTRY-002` | 👀 Review the draft | Listen to or read the customer’s name, what they bought, what they paid, and what they still owe. |
| <a name="entry-003"></a>`ENTRY-003` | ✏️ Correct a detail | Say or type what needs to change. Sajelly keeps the other details as they are and asks if your correction is unclear. |
| <a name="entry-004"></a>`ENTRY-004` | ✅ Confirm the entry | If someone else changed the entry, review their changes first. Only the details you confirm become part of your business records. Sajelly tells you whether the entry was saved. |
| <a name="entry-005"></a>`ENTRY-005` | ❌ Cancel the entry | Stop without adding the draft to your business records. |
| <a name="entry-006"></a>`ENTRY-006` | 💬 Fill in missing details | Start with what you know. If something is missing or doesn’t add up, Sajelly asks a question and keeps the details you already gave. |
| <a name="entry-007"></a>`ENTRY-007` | 👥 Choose the right customer | Tell customers apart even when they share a name. Review the existing details before deciding whether to replace them. |
| <a name="entry-008"></a>`ENTRY-008` | ⏸️ Resume a draft | Pick up where you left off, with your corrections in place. A trusted helper with access can continue the draft too. |
| <a name="entry-009"></a>`ENTRY-009` | 🕰️ Revisit a saved entry | Review the saved details, listen to the original recording, and check earlier corrections. |

**Recording limits.** Each recording supports up to 3 minutes of captured audio and up to 2 MB. Pauses don’t count toward the time limit. [Recording requirements (VOICE-005)](requirements/voice_interaction.md#voice-005--record-customer-information)

**How we know it works.** A business owner or trusted helper can complete an entry, correct a mistake, and confirm an accurate record without technical assistance. An owner who can’t read or write can do this by speaking and listening.

**Delivery scope.** The first release covers a subset of these capabilities. See the [voice interaction epic](../planning/epics/EPIC-002-interaction-layer/README.md#first-slice-product-scope) for the backend scope.

### 🔐 Account access

| Reference | Capability | What you can do |
|---|---|---|
| <a name="access-001"></a>`ACCESS-001` | Sign in | Sign in to your Sajelly account. |
| <a name="access-002"></a>`ACCESS-002` | Choose trusted helpers | As the owner, choose who can help manage your business records and give them access. |
| <a name="access-003"></a>`ACCESS-003` | Sign up | Create your Sajelly account. |

**Delivery scope.** Sign-up and trusted helper permissions are planned for a later release.
