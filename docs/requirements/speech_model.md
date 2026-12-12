# Speech Model Requirements

The Speech Model understands speech and speaks supplied text.

### SPEECH-MODEL-001 — Understand Speech

**Product:** [ENTRY-001](../product_definition.md#entry-001), [ENTRY-002](../product_definition.md#entry-002), [ENTRY-003](../product_definition.md#entry-003), [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

Interpret decoded WAV supplied by [AUDIO-001](audio_decoder.md#audio-001--decode-a-recording), using the current note and previous model reply when available. Return a reply in the user's language (Egyptian Arabic for the first release), with the complete proposed note if new or changed information is understood; otherwise return no proposed note. Sajelly retains its current note when no proposal is returned. The previous reply supplies conversational context even when no note exists.

Represent understood customer and sale information according to [CUST-001](customers.md#cust-001--customer-information) and [SALE-001](sales.md#sale-001--sale-information). Preserve stated amounts, including invalid or conflicting amounts, without guessing, rounding or silently correcting them. Sajelly, not the model, owns validation and calculated amounts under [SALE-002](sales.md#sale-002--financial-rules) and [SALE-003](sales.md#sale-003--financial-consistency). The model explains validation findings supplied by Sajelly. It never authorizes confirmation or persistence.

Follow [VOICE-001](voice_interaction.md#voice-001--describe-one-customer) and [VOICE-003](voice_interaction.md#voice-003--correct-through-voice-or-typing). Ask short, relevant questions rather than inventing uncertain information. Financial clarification and recovery follow [VOICE-002](voice_interaction.md#voice-002--clarify-financial-information), [VOICE-004](voice_interaction.md#voice-004--resolve-incomplete-or-unclear-information) and [VOICE-006](voice_interaction.md#voice-006--recover-from-recording-and-processing-failures).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| <a id="ac-speech-model-001-001"></a>No understandable information | **Given** decoded speech with no understandable information and no current note<br>**When** interpreted<br>**Then** no proposed note and a reply requesting repetition. | [TC-SPEECH-MODEL-001-001](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-001) |
| <a id="ac-speech-model-001-002"></a>Partial information | **Given** speech providing a customer's name and product but no payment<br>**When** interpreted<br>**Then** the known name and product are returned, payment is unspecified, and the reply identifies missing information without guessing. | [TC-SPEECH-MODEL-001-002](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-002) |
| <a id="ac-speech-model-001-003"></a>Complete information | **Given** each of the [four approved recording fixtures](../../product-backlog/data/voice_entry/audio_transcript.json)<br>**When** interpreted<br>**Then** each customer field, product and stated amount matches the approved expected output, and the reply conveys the understood facts without adding unsupported information. | [TC-SPEECH-MODEL-001-003](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-003) |
| <a id="ac-speech-model-001-004"></a>Invalid financial information | **Given** speech stating total 10,000 and paid 15,000, or a fractional stated amount<br>**When** interpreted<br>**Then** the note preserves those stated values exactly; the model does not silently normalize or decide that they are valid. | [TC-SPEECH-MODEL-001-004](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-004), [TC-SPEECH-MODEL-001-005](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-005) |
| <a id="ac-speech-model-001-006"></a>Financial clarification | **Given** Sajelly supplies a validation finding that total 15,000, paid 3,000 and stated remaining 13,000 conflict with the calculated 12,000<br>**When** a reply explaining the finding is requested<br>**Then** the reply communicates the conflict and asks which amount to correct, without replacing the stated remaining. | [TC-SPEECH-MODEL-001-006](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-006) |
| <a id="ac-speech-model-001-007"></a>Correction in context | **Given** a current note with total 15,000, paid 3,000 and identified customer and products<br>**When** the user says «هو دفع ٤ آلاف مش ٣»<br>**Then** the proposed whole note has paid 4,000, preserves unrelated fields and distinguishes stated from calculated values; the reply reflects the correction. | [TC-SPEECH-MODEL-001-007](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-007) |
| <a id="ac-speech-model-001-008"></a>Answer to previous question | **Given** a note or empty note context and previous reply «الحساب كام؟»<br>**When** the user says «تلات تلاف»<br>**Then** the proposal records total 3,000, not payment or remaining, without inventing other fields. | [TC-SPEECH-MODEL-001-008](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-008) |
| <a id="ac-speech-model-001-009"></a>Ambiguous correction | **Given** a current note with two ovens and an unclear reference to one<br>**When** interpreted<br>**Then** no proposed note is returned; the reply asks which oven and offers the known alternatives. | [TC-SPEECH-MODEL-001-009](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-009) |
| <a id="ac-speech-model-001-010"></a>Unclear or unchanged correction | **Given** a current note and unintelligible speech or no new information<br>**When** interpreted<br>**Then** no proposed note; reply requests repetition if unclear, otherwise acknowledges the existing information. | [TC-SPEECH-MODEL-001-010](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-010), [TC-SPEECH-MODEL-001-011](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-011) |
| <a id="ac-speech-model-001-012"></a>Multiple customers | **Given** speech describing more than one customer<br>**When** interpreted<br>**Then** no proposed note; the reply requests one customer at a time without combining or arbitrarily choosing one. | [TC-SPEECH-MODEL-001-012](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-012) |
| <a id="ac-speech-model-001-013"></a>Technical failure | **Given** decoded audio and optional context<br>**When** the model cannot return a usable result<br>**Then** report technical failure, not successful clarification; no proposal or successful reply is returned and Sajelly retains the current note. | [TC-SPEECH-MODEL-001-013](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-013) |
| <a id="ac-speech-model-001-014"></a>Confirmation authority | **Given** a spoken instruction to save<br>**When** interpreted<br>**Then** no confirmed business record is created or modified. | [TC-SPEECH-MODEL-001-014](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-001-014) |

Fixture expected outputs must be agreed before claiming accuracy: first/middle/last names, identifying note and permitted product normalization follow [VOICE-001](voice_interaction.md#voice-001--describe-one-customer). The Tester assesses actual model responses separately from adapter correctness.

### SPEECH-MODEL-002 — Generate Speech

**Product:** [ENTRY-002](../product_definition.md#entry-002). Supports [VOICE-007](voice_interaction.md#voice-007--spoken-review-and-feedback).

**Requirement**

Speak supplied non-empty text in the intended language using a configured supported voice. Return playable audio expressing the supplied words, amounts and meaning without additions, omissions or rephrasing. This capability does not compose a new reply.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| <a id="ac-speech-model-002-001"></a>Generate speech | **Given** «الحساب خمستاشر ألف جنيه، دفع تلات آلاف، باقي اتناشر ألف» and a supported voice<br>**When** speech is requested<br>**Then** the audio plays and an Egyptian Arabic listener can transcribe the supplied words and all three amounts without added, omitted or changed content. | [TC-SPEECH-MODEL-002-001](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-002-001) |
| <a id="ac-speech-model-002-002"></a>Configured voice | **Given** a supported configured voice<br>**When** speech is generated<br>**Then** the request uses that voice and the returned speech matches the supported voice reference. | [TC-SPEECH-MODEL-002-002](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-002-002) |
| <a id="ac-speech-model-002-003"></a>Empty text | **Given** empty or whitespace-only text<br>**When** speech is requested<br>**Then** invalid input is reported and no audio is generated. | [TC-SPEECH-MODEL-002-003](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-002-003) |
| <a id="ac-speech-model-002-004"></a>Technical failure | **Given** valid supplied text and supported voice configuration<br>**When** generation fails or produces unusable audio<br>**Then** technical failure is reported without returning unusable audio as success. | [TC-SPEECH-MODEL-002-004](../../ai_assistant/activities/feature/speech-model/verification-report.md#tc-speech-model-002-004) |

Supported voices, exact audio format and configuration validation belong to design. The decoder owns input decoding and the application owns recording acceptance; do not repeat those policies here.
