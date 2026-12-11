# Speech Model Requirements

The Speech Model enables Sajelly to understand spoken information and communicate with its users naturally through speech.

This document defines the expected behavior of two capabilities:

- 🎙️ **MODEL-001 — Understand Speech**
- 🔊 **MODEL-002 — Generate Speech**

### 🎙️ MODEL-001 — Understand Speech

**Product reference:** [SPEECH-001 — Describe One Customer](../product_definition.md#speech-001--describe-one-customer), [SPEECH-002 — Review Customer Details](../product_definition.md#speech-002--review-customer-details), [SPEECH-003 — Correct by Voice or Typing](../product_definition.md#speech-003--correct-by-voice-or-typing).

**Requirement**

The Speech Model shall receive valid decoded audio and the current draft, if one exists. It shall interpret the audio in the context of that draft and return the structured information it understands, when available, together with a reply to the user. Each proposed correction shall represent the complete note as currently understood, not only the changed fields.

The first recording has no draft. Each subsequent correction uses the latest draft as context.

The structured information shall represent the customer and sale information defined by [CUST-001](customers.md#cust-001--customer-information) and [SALE-001](sales.md#sale-001--sale-information), including explicitly stated financial amounts. Financial rules and calculated values are governed by [SALE-002](sales.md#sale-002--financial-rules) and [SALE-003](sales.md#sale-003--financial-consistency). The interpretation shall preserve understood information even when it is financially invalid; the Speech Model shall not silently change a stated value to make it valid.

The reply shall follow [VOICE-001 through VOICE-004](voice_interaction.md#voice-001--describe-one-customer) and support review or clarification in the user's language (Egyptian Arabic for the first release).

- **Cooperation:** Guide the user with short, relevant questions and known options when clarification is needed.
- **Transparency:** Communicate missing, unclear or inconsistent information.
- **Faithfulness:** Preserve what the user said. Do not invent or silently change information.

The Speech Model shall not confirm or persist financial records. Confirmation authority follows [DRAFT-005](drafts.md#draft-005--confirm-reviewed-draft). Technical failure shall be distinguishable from a successful interpretation that requires clarification.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| No understandable information | **Given** valid decoded audio containing no understandable customer or sale information and no current draft<br>**When** interpreted<br>**Then** no structured information is returned, and the reply asks the user to repeat or clarify. | — |
| Partial information | **Given** audio containing some understandable information for one customer and no current draft<br>**When** interpreted<br>**Then** understood information is returned, unknown fields remain unspecified, and the reply asks for needed clarification. | — |
| Complete information | **Given** audio containing complete, unambiguous and financially consistent information for one customer<br>**When** interpreted<br>**Then** the structured information accurately reflects the stated details and the reply communicates the understood information for review, without unnecessary clarification. | — |
| Financial rule violation | **Given** understandable information for one customer that violates SALE-002 or conflicts under SALE-003<br>**When** interpreted and the financial issue is identified according to those requirements<br>**Then** the stated information is preserved without rounding, guessing or silent adjustment, and the reply explains the issue and asks for correction. | — |
| Correction in context | **Given** a current draft and audio containing an unambiguous correction<br>**When** interpreted<br>**Then** the complete corrected note is returned with unrelated information preserved and a reply for review or clarification. Stated amounts remain distinct from calculated values; unresolved conflicts follow SALE-003. | — |
| Ambiguous correction | **Given** a current draft and an ambiguous requested correction<br>**When** interpreted<br>**Then** the draft information is returned unchanged and the reply asks for clarification, offering relevant known options when available. | — |
| Unclear correction | **Given** a current draft and audio from which no correction can be understood<br>**When** interpreted<br>**Then** the current draft information is returned unchanged and the reply asks the user to repeat or clarify. | — |
| Multiple customers | **Given** audio describing more than one customer<br>**When** interpreted<br>**Then** no new note is returned, any existing draft is preserved, and the reply asks the user to describe one customer at a time without combining details or choosing a customer arbitrarily. | — |
| Technical failure | **Given** valid decoded audio and an optional current draft<br>**When** the Speech Model cannot complete interpretation or produce a usable result<br>**Then** it reports technical failure, returns no new note, and does not change the existing draft. Sajelly communicates the failure and asks the user to try again, in accordance with VOICE-006. | — |
| Confirmation authority | **Given** an initial recording or correction, including a spoken instruction to save<br>**When** interpreted<br>**Then** interpretation does not confirm or persist any financial record; only the explicit user confirmation defined by DRAFT-005 can authorize that action. | — |

### 🔊 MODEL-002 — Generate Speech

**Product reference:** [SPEECH-002 — Review Customer Details](../product_definition.md#speech-002--review-customer-details).

**Requirement**

The Speech Model shall convert supplied non-empty text into playable, intelligible spoken audio using a configurable voice, without changing, omitting or introducing content. Speech generation expresses the supplied text; it does not generate a new reply.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Generate speech | **Given** non-empty text in the intended language and a supported voice configuration<br>**When** speech is requested<br>**Then** playable, intelligible audio faithfully speaks the supplied text in that language, without adding, omitting or rephrasing content. | — |
| Configured voice | **Given** a supported configured voice<br>**When** speech is generated successfully<br>**Then** the resulting audio uses the configured voice. | — |
| Empty text | **Given** empty or whitespace-only text<br>**When** speech is requested<br>**Then** invalid input is reported and no audio is generated. | — |
| Technical failure | **Given** valid text and supported voice configuration<br>**When** speech generation fails or produces unusable audio<br>**Then** technical failure is reported without returning unusable audio as a successful result. | — |
