# Speech Model Requirements

The Speech Model understands speech and speaks supplied text.

### 🎙️ MODEL-001 — Understand Speech

**Product:** [SPEECH-001](../product_definition.md#speech-001--describe-one-customer), [SPEECH-002](../product_definition.md#speech-002--review-customer-details), [SPEECH-003](../product_definition.md#speech-003--correct-by-voice-or-typing), [SPEECH-004](../product_definition.md#speech-004--resolve-incomplete-or-invalid-details) (later clarification workflow).

**Requirement**

Interpret decoded WAV supplied by [AUDIO-001](audio_decoder.md#audio-001--decode-a-recording), using the current note and previous model reply when available. Return a reply in the user's language (Egyptian Arabic for the first release), with the complete proposed note if new or changed information is understood; otherwise return no proposed note. Sajelly retains its current note when no proposal is returned. The previous reply supplies conversational context even when no note exists.

Represent understood customer and sale information according to [CUST-001](customers.md#cust-001--customer-information) and [SALE-001](sales.md#sale-001--sale-information). Preserve stated amounts, including invalid or conflicting amounts, without guessing, rounding or silently correcting them. Sajelly, not the model, owns validation and calculated amounts under [SALE-002](sales.md#sale-002--financial-rules) and [SALE-003](sales.md#sale-003--financial-consistency). The model explains validation findings supplied by Sajelly when the financial clarification workflow is realized. It never authorizes confirmation or persistence.

Follow [VOICE-001](voice_interaction.md#voice-001--describe-one-customer) and [VOICE-003](voice_interaction.md#voice-003--correct-through-voice-or-typing). Ask short, relevant questions rather than inventing uncertain information. The broader missing/invalid-detail resolution workflow ([VOICE-002](voice_interaction.md#voice-002--clarify-financial-information), [VOICE-004](voice_interaction.md#voice-004--resolve-incomplete-or-unclear-information)) is deferred from the first slice.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| No understandable information | **Given** decoded speech with no understandable information and no current note<br>**When** interpreted<br>**Then** no proposed note and a reply requesting repetition. | — |
| Partial information | **Given** speech providing a customer's name and product but no payment<br>**When** interpreted<br>**Then** the known name and product are returned, payment is unspecified, and the reply identifies missing information without guessing. | — |
| Complete information | **Given** each of the [four approved recording fixtures](../../product-backlog/data/voice_entry/audio_transcript.json)<br>**When** interpreted<br>**Then** each customer field, product and stated amount matches the approved expected output, and the reply conveys the understood facts without adding unsupported information. | — |
| Invalid financial information | **Given** speech stating total 10,000 and paid 15,000, or a fractional stated amount<br>**When** interpreted<br>**Then** the note preserves those stated values exactly; the model does not silently normalize or decide that they are valid. | — |
| Financial clarification (later) | **Given** Sajelly supplies a validation finding that total 15,000, paid 3,000 and stated remaining 13,000 conflict with the calculated 12,000<br>**When** a reply explaining the finding is requested<br>**Then** the reply communicates the conflict and asks which amount to correct, without replacing the stated remaining. | — |
| Correction in context | **Given** a current note with total 15,000, paid 3,000 and identified customer and products<br>**When** the user says «هو دفع ٤ آلاف مش ٣»<br>**Then** the proposed whole note has paid 4,000, preserves unrelated fields and distinguishes stated from calculated values; the reply reflects the correction. | — |
| Answer to previous question | **Given** a note or empty note context and previous reply «الحساب كام؟»<br>**When** the user says «تلات تلاف»<br>**Then** the proposal records total 3,000, not payment or remaining, without inventing other fields. | — |
| Ambiguous correction | **Given** a current note with two ovens and an unclear reference to one<br>**When** interpreted<br>**Then** no proposed note is returned; the reply asks which oven and offers the known alternatives. | — |
| Unclear or unchanged correction | **Given** a current note and unintelligible speech or no new information<br>**When** interpreted<br>**Then** no proposed note; reply requests repetition if unclear, otherwise acknowledges the existing information. | — |
| Multiple customers | **Given** speech describing more than one customer<br>**When** interpreted<br>**Then** no proposed note; the reply requests one customer at a time without combining or arbitrarily choosing one. | — |
| Technical failure | **Given** decoded audio and optional context<br>**When** the model cannot return a usable result<br>**Then** report technical failure, not successful clarification; no proposal or successful reply is returned and Sajelly retains the current note. Recovery under VOICE-006 is deferred. | — |
| Confirmation authority | **Given** a spoken instruction to save<br>**When** interpreted<br>**Then** no confirmed business record is created or modified. | — |

Fixture expected outputs must be agreed before claiming accuracy: first/middle/last names, identifying note and permitted product normalization follow [VOICE-001](voice_interaction.md#voice-001--describe-one-customer). The Tester assesses actual model responses separately from adapter correctness.

### 🔊 MODEL-002 — Generate Speech

**Product:** [SPEECH-002](../product_definition.md#speech-002--review-customer-details). Supports [VOICE-007](voice_interaction.md#voice-007--spoken-review-and-feedback).

**Requirement**

Speak supplied non-empty text in the intended language using a configured supported voice. Return playable audio expressing the supplied words, amounts and meaning without additions, omissions or rephrasing. This capability does not compose a new reply.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Generate speech | **Given** «الحساب خمستاشر ألف جنيه، دفع تلات آلاف، باقي اتناشر ألف» and a supported voice<br>**When** speech is requested<br>**Then** the audio plays and an Egyptian Arabic listener can transcribe the supplied words and all three amounts without added, omitted or changed content. | — |
| Configured voice | **Given** a supported configured voice<br>**When** speech is generated<br>**Then** the request uses that voice and the returned speech matches the supported voice reference. | — |
| Empty text | **Given** empty or whitespace-only text<br>**When** speech is requested<br>**Then** invalid input is reported and no audio is generated. | — |
| Technical failure | **Given** valid supplied text and supported voice configuration<br>**When** generation fails or produces unusable audio<br>**Then** technical failure is reported without returning unusable audio as success. | — |

Supported voices, exact audio format and configuration validation belong to design. The decoder owns input decoding and the application owns recording acceptance; do not repeat those policies here.
