# Speech Model Requirements

The Speech Model understands speech and speaks supplied text.

### SPEECH-MODEL-001 — Understand Speech

**Product:** [ENTRY-001](../product_definition.md#entry-001), [ENTRY-002](../product_definition.md#entry-002), [ENTRY-003](../product_definition.md#entry-003), [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

Sajelly gives the Speech Model a [decoded recording](audio_decoder.md#audio-001--decode-a-recording) and, when available, the current note and the model's previous reply.

The model returns a reply in the user's language (Egyptian Arabic for the first release). When it understands new information or a correction, it returns an updated note containing all understood information, including unchanged details. Missing information remains unspecified. If the model understands nothing new, it returns no proposed note.

The model follows [CUST-001](customers.md#cust-001--customer-information) and [SALE-001](sales.md#sale-001--sale-information) when describing the customer and sale. It preserves the amounts the user states, even if they are invalid or conflicting.

Sajelly checks the amounts and calculates the remaining balance according to [SALE-002](sales.md#sale-002--financial-rules) and [SALE-003](sales.md#sale-003--financial-consistency). When Sajelly provides a validation finding, the model explains it and asks the user to clarify. The model does not validate, silently correct amounts, confirm or save a record.

The model asks short, relevant questions rather than guessing, following [VOICE-001](voice_interaction.md#voice-001--describe-one-customer), [VOICE-002](voice_interaction.md#voice-002--clarify-financial-information), [VOICE-003](voice_interaction.md#voice-003--correct-through-voice-or-typing) and [VOICE-004](voice_interaction.md#voice-004--resolve-incomplete-or-unclear-information). Sajelly owns recovery under [VOICE-006](voice_interaction.md#voice-006--recover-from-recording-and-processing-failures).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| <a id="ac-speech-model-001-003"></a>🎙️ Complete information | **Given** a user describes one customer, their products and financial amounts clearly<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model returns the customer, products and stated amounts, and a reply conveying the understood facts without adding information. | [TC-SPEECH-MODEL-001-003](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-003) |
| <a id="ac-speech-model-001-002"></a>🧩 Missing information | **Given** a user describes a customer and products but does not state the payment<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model returns the understood customer and products, leaves payment unspecified and asks for the missing information. | [TC-SPEECH-MODEL-001-002](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-002) |
| <a id="ac-speech-model-001-007"></a>✏️ Correction | **Given** Sajelly has a note with a customer, products, total and payment, and the user clearly corrects the payment<br>**When** Sajelly gives the model the recording and current note<br>**Then** the model returns the updated note with the corrected payment and unchanged unrelated details. Its reply reflects the correction. | [TC-SPEECH-MODEL-001-007](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-007) |
| <a id="ac-speech-model-001-008"></a>💬 Answer to a question | **Given** the model previously asked for the total, with or without a current note<br>**When** Sajelly gives the model the user's spoken answer and previous reply, with the note if available<br>**Then** the model records the stated total, not the payment or remaining balance, preserves known details and invents no missing information. | [TC-SPEECH-MODEL-001-008](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-008) |
| <a id="ac-speech-model-001-009"></a>❓ Unclear correction | **Given** the current note contains two ovens and the user asks to correct one without making clear which<br>**When** Sajelly gives the model the recording and current note<br>**Then** the model returns no proposed note and asks which oven the user means, offering the known alternatives. | [TC-SPEECH-MODEL-001-009](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-009) |
| <a id="ac-speech-model-001-001"></a>🔁 Unclear speech | **Given** a user speaks but the recording contains no understandable information, with or without a current note<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model returns no proposed note and asks the user to repeat. | [TC-SPEECH-MODEL-001-001](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-001)<br>[TC-SPEECH-MODEL-001-010](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-010) |
| <a id="ac-speech-model-001-010"></a>📝 Nothing new | **Given** the current note already contains everything the user states<br>**When** Sajelly gives the model the recording and current note<br>**Then** the model returns no proposed note and acknowledges the existing information. | [TC-SPEECH-MODEL-001-011](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-011) |
| <a id="ac-speech-model-001-012"></a>👥 Several customers | **Given** a user describes more than one customer<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model returns no proposed note and asks for one customer at a time, without merging or choosing customers. | [TC-SPEECH-MODEL-001-012](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-012) |
| <a id="ac-speech-model-001-004"></a>💰 Invalid amounts | **Given** a user states a payment greater than the total or a fractional amount<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model preserves the stated amounts without rounding, correcting or deciding their validity. | [TC-SPEECH-MODEL-001-004](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-004)<br>[TC-SPEECH-MODEL-001-005](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-005) |
| <a id="ac-speech-model-001-006"></a>🧮 Conflicting amounts | **Given** the stated remaining balance differs from the balance calculated by Sajelly<br>**When** Sajelly asks the model to explain the validation finding<br>**Then** the model explains the conflict and asks which amount to correct, without replacing the stated remaining balance. | [TC-SPEECH-MODEL-001-006](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-006) |
| 🗣️ Reply language | **Given** a user speaks Egyptian Arabic in the first release<br>**When** Sajelly asks the model to understand the recording<br>**Then** the model's conversational reply is in Egyptian Arabic. | |
| <a id="ac-speech-model-001-013"></a>❌ Technical failure | **Given** Sajelly supplies a decoded recording and any available context<br>**When** the model fails to return a usable result<br>**Then** the model reports a technical failure, not a clarification or successful result, and returns no proposed note or conversational reply. | [TC-SPEECH-MODEL-001-013](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-001-013) |

The model does not calculate the remaining balance or authorize confirmation. Spoken save instructions do not trigger confirmation; see [VOICE-003](voice_interaction.md#voice-003--correct-through-voice-or-typing).

### SPEECH-MODEL-002 — Generate Speech

**Product:** [ENTRY-002](../product_definition.md#entry-002). Supports [VOICE-007](voice_interaction.md#voice-007--spoken-review-and-feedback).

**Requirement**

Sajelly gives the Speech Model text to speak in the intended language using a configured supported voice.

The model returns playable audio of the supplied text. It preserves the words, amounts and meaning without adding, omitting or rephrasing them.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| <a id="ac-speech-model-002-001"></a>🔊 Speak text | **Given** Sajelly provides non-empty text in Egyptian Arabic containing words and financial amounts<br>**When** Sajelly asks the model to speak the text<br>**Then** the model returns playable audio in the supplied language. An Egyptian Arabic listener can transcribe the supplied words and amounts without additions, omissions or changes. | [TC-SPEECH-MODEL-002-001](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-002-001) |
| <a id="ac-speech-model-002-002"></a>🗣️ Configured voice | **Given** Sajelly has configured a supported voice<br>**When** Sajelly asks the model to speak valid text<br>**Then** the returned speech matches the configured voice. | [TC-SPEECH-MODEL-002-002](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-002-002) |
| <a id="ac-speech-model-002-003"></a>📭 Empty text | **Given** Sajelly supplies empty or whitespace-only text<br>**When** Sajelly asks the model to speak the text<br>**Then** the model reports invalid input and returns no audio. | [TC-SPEECH-MODEL-002-003](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-002-003) |
| <a id="ac-speech-model-002-004"></a>❌ Technical failure | **Given** Sajelly supplies valid text and a supported voice<br>**When** the model fails to generate playable audio<br>**Then** the model reports a technical failure instead of returning unusable audio as success. | [TC-SPEECH-MODEL-002-004](../../planning/epics/EPIC-002-interaction-layer/TASK-024-speech-model-execution/verification-report.md#tc-speech-model-002-004) |

Supported voices, exact audio formats and configuration validation belong to design. Recording acceptance belongs to [VOICE-005](voice_interaction.md#voice-005--record-customer-information).
