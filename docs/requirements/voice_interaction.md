# Voice Interaction Requirements

Users speak to Sajelly to describe, review and correct customer information.

These requirements describe what Sajelly does when a user speaks or records information. [Customer](customers.md), [sales](sales.md), [draft](drafts.md) and [audio decoder](audio_decoder.md) rules remain in their own requirements. Speech understanding uses [SPEECH-MODEL-001](speech_model.md#speech-model-001--understand-speech) and speech generation uses [SPEECH-MODEL-002](speech_model.md#speech-model-002--generate-speech). The term **draft** follows the definition in [Draft Requirements](drafts.md).

### VOICE-001 — Describe One Customer

**Product:** [ENTRY-001](../product_definition.md#entry-001).

**Requirement**

When a user records one customer's purchases and payments, Sajelly creates a draft containing the information it understands, following [Customer Requirements](customers.md), [Sales Requirements](sales.md), and [Draft Requirements](drafts.md).

If the user describes several customers in one recording, Sajelly asks for one customer at a time. It does not combine their details.

Sajelly clarifies incomplete or uncertain information according to [VOICE-004](#voice-004--resolve-incomplete-or-unclear-information).

Creating a draft does not create or change confirmed business records.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| One customer, one product | **Given** a recording describing one customer with one product<br>**When** Sajelly understands the user's recording<br>**Then** the draft contains the understood customer, product, and financial information. |  |
| One customer, several products | **Given** a recording describing one customer with multiple products<br>**When** Sajelly understands the user's recording<br>**Then** all products remain associated with that customer's draft. |  |
| The four supplied recordings | **Given** each of the [four supplied recordings and expected customer records](../../backend/test/data/voice_entry/audio_transcript.json)<br>**When** Sajelly understands each recording<br>**Then** the draft matches the approved structured expected output. |  |
| Several customers in one recording | **Given** a recording describing multiple customers<br>**When** Sajelly identifies more than one customer<br>**Then** it preserves the recording and asks the user to provide or clarify one customer at a time without merging their information. |  |
| Confirmed records untouched | **Given** a successfully processed recording<br>**When** Sajelly creates the draft<br>**Then** confirmed business records remain unchanged. |  |

**Fixture verification note**

The supplied recordings remain the initial acceptance references.

Before claiming complete fixture verification, the expected outputs must explicitly define first, middle (when present), and last names and the identifying note (when present), consistent with CUST-001.

The acceptance data must also define how product descriptions are compared, including any permitted text normalization.

Do not infer these expected values independently during implementation or testing.

### VOICE-002 — Clarify Financial Information

**Product:** [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

When [Sales Requirements](sales.md) identify missing, invalid or conflicting amounts, Sajelly explains the problem and asks the user to clarify.

Sajelly asks questions according to [VOICE-004](#voice-004--resolve-incomplete-or-unclear-information).

Sajelly preserves the amounts the user stated.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| No initial payment | **Given** a recording without an initial payment<br>**When** Sajelly interprets it<br>**Then** it asks how much was paid as عربون without requiring the other details again. |  |
| An amount that breaks SALE-002 | **Given** a financial value that violates SALE-002<br>**When** Sajelly checks the amount and finds the violation<br>**Then** Sajelly explains the problem and requests correction. |  |
| Stated remaining conflicts | **Given** total 15,000 EGP, paid 3,000 EGP, and spoken remaining 13,000 EGP<br>**When** Sajelly checks the amounts<br>**Then** it explains that the calculated remaining is 12,000 EGP and asks which amount should be corrected. |  |
| Unresolved inconsistency | **Given** an unresolved financial inconsistency<br>**When** the user continues without clarifying the amounts<br>**Then** Sajelly preserves the provided information without treating the issue as resolved. |  |
| Corrected amounts | **Given** corrected financial information<br>**When** Sajelly understands the user's correction<br>**Then** Sajelly updates the draft according to [DRAFT-003](drafts.md#draft-003--apply-corrections-to-a-draft) and offers it for review. |  |

### VOICE-003 — Correct Through Voice or Typing

**Product:** [ENTRY-003](../product_definition.md#entry-003).

**Requirement**

The user can correct a draft by speaking or typing. Speaking is the primary way to correct a draft; typing is optional.

Sajelly uses the current conversation and selected draft to understand the correction.

Sajelly understands references such as pronouns when the intended customer, draft and change are clear. Otherwise, it asks what the user means before changing the customer or sale.

Sajelly applies understood corrections according to [DRAFT-003](drafts.md#draft-003--apply-corrections-to-a-draft).

Clarification follows [VOICE-004](#voice-004--resolve-incomplete-or-unclear-information).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Spoken payment correction | **Given** طارق حسين is the unambiguous active customer with total 15,000 EGP and paid 3,000 EGP<br>**When** the user says "هو دفع ٤ آلاف مش ٣"<br>**Then** Sajelly changes paid to 4,000 EGP and remaining to 11,000 EGP, keeping unrelated details. |  |
| Correction after resuming | **Given** a user resumes a selected draft in a new session<br>**When** they make an unambiguous correction<br>**Then** Sajelly uses that draft as context without requiring the customer's name again. |  |
| Pronoun with no customer | **Given** no unambiguous customer context<br>**When** the user makes a pronoun-only correction<br>**Then** Sajelly requests clarification without modifying customer or sale information. |  |
| Another name: clarify first | **Given** طارق حسين is active<br>**When** the user says "لا، محمد أحمد دفع ٤ آلاف" and the intended action is unclear<br>**Then** Sajelly asks whether the user means a different customer or intends to correct the active customer's name and payment. No changes are applied before clarification. |  |
| Typed correction | **Given** the user types a correction to one detail<br>**When** Sajelly understands and applies the user's correction<br>**Then** Sajelly changes the draft according to [DRAFT-003](drafts.md#draft-003--apply-corrections-to-a-draft). |  |
| Spoken save instruction | **Given** a spoken instruction to save a record<br>**When** Sajelly interprets it<br>**Then** it does not trigger confirmation, according to DRAFT-005. |  |

### VOICE-004 — Resolve Incomplete or Unclear Information

**Product:** [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

When the user's information is missing or unclear, Sajelly keeps what it already understands and asks a short question about what is missing or unclear, normally one issue at a time. The user can answer by speaking or typing.

Sajelly does not repeat answered questions, invent information or silently resolve uncertainty.

Financial clarification follows [VOICE-002](#voice-002--clarify-financial-information).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Missing last name | **Given** a recording provides a first name but not a last name<br>**When** Sajelly processes it<br>**Then** it preserves the first name and asks for the missing last name. |  |
| Partly understood speech | **Given** partially understood speech<br>**When** Sajelly shows or reads the understood information<br>**Then** Sajelly keeps the understood information and identifies what is unclear. |  |
| Missing information supplied | **Given** a user supplies missing information<br>**When** Sajelly understands the user's answer<br>**Then** Sajelly adds the new information to the draft and keeps unrelated details. |  |
| Ambiguous value | **Given** an ambiguous value<br>**When** Sajelly cannot determine which value the user means<br>**Then** Sajelly requests clarification instead of guessing. |  |
| Nothing left to clarify | **Given** all required information is present, unambiguous, valid, and free of unresolved issues<br>**When** Sajelly evaluates the draft<br>**Then** it does not request unnecessary clarification. |  |
| All issues resolved | **Given** all issues are resolved<br>**When** Sajelly updates the draft<br>**Then** Sajelly offers the draft for review without confirming it automatically. |  |

### VOICE-005 — Record Customer Information

**Product:** [ENTRY-001](../product_definition.md#entry-001), [ENTRY-005](../product_definition.md#entry-005).

Users can record customer information and corrections directly in Sajelly.

#### Recording acceptance and rejection

Sajelly checks each recording before asking the Speech Model to understand it. All checks must pass. A single failed check is enough to reject the recording, even when other properties cannot be checked.

When checking one constraint, assume the others hold wherever they can be checked.

##### Check the encoded size

Before decoding, Sajelly checks that the recording contains 1 to 2,000,000 bytes (2 MB), inclusive.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Valid size accepted | **Given** a recording within the permitted encoded size range<br>**When** the user sends the recording<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-009](../../backend/test/speech_entry/unit/test_service.py) · unit |
| Invalid size rejected | **Given** a recording outside the permitted encoded size range<br>**When** the user sends the recording<br>**Then** Sajelly rejects it before decoding and explains why: it is empty, or it is over the size limit. | [TC-VOICE-005-010](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-011](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-012](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-013](../../backend/test/speech_entry/unit/test_service.py) · unit |

##### Decode the audio and check its duration

Sajelly asks [AUDIO-001](audio_decoder.md#audio-001--decode-a-recording) to decode the recording into the format the Speech Model needs, with a limit of 180 seconds (3 minutes). The captured audio must be longer than zero seconds and no longer than 180 seconds. Pauses do not count.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Decodable audio accepted | **Given** a recording containing decodable audio samples<br>**When** the user sends the recording<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Undecodable audio rejected | **Given** a recording without decodable audio samples<br>**When** the user sends the recording<br>**Then** Sajelly rejects it before speech processing and explains that the user should record again. | [TC-VOICE-005-008](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-018](../../backend/test/speech_entry/unit/test_service.py) · unit |
| Valid duration accepted | **Given** a recording within the permitted captured audio duration<br>**When** the user sends the recording<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-014](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Invalid duration rejected | **Given** a recording exceeding the permitted captured audio duration<br>**When** the user sends the recording<br>**Then** Sajelly rejects it and explains the duration limit. | [TC-VOICE-005-015](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-016](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-017](../../backend/test/speech_entry/integration/test_service_media.py) · integration |

##### Check the source container

After decoding, Sajelly checks the original container reported by the decoder. Only Matroska, including WebM, is accepted.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Supported format accepted | **Given** a recording in a supported container<br>**When** the user sends the recording<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Unsupported format rejected | **Given** a recording in an unsupported container<br>**When** the user sends the recording<br>**Then** Sajelly rejects it and explains that the user should record again. | [TC-VOICE-005-005](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-006](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-007](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-008](../../backend/test/speech_entry/unit/test_service.py) · unit |

##### Handle corrections and explain rejections

Sajelly checks initial and correction recordings in the same way. If a check fails, Sajelly explains why and lets the user record again.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Correction recording | **Given** a correction recording<br>**When** the user sends the recording<br>**Then** Sajelly applies the same format, size, duration and decodable audio checks as for an initial recording. |  |
| Rejected recording reported | **Given** a rejected recording<br>**When** Sajelly reports the result<br>**Then** it does not claim successful submission. |  |

#### Recording controls and limits

When the user pauses, Sajelly keeps the captured audio. The user can resume or send it. When either recording limit is reached, Sajelly pauses recording, keeps the audio and offers **Send** or **Restart**.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Pause and resume | **Given** the user pauses an in-progress recording<br>**When** they choose Resume<br>**Then** recording continues with the previously captured audio intact. |  |
| Send while paused | **Given** the recording is paused<br>**When** the user chooses Send<br>**Then** the captured audio is submitted without requiring Resume. |  |
| Size limit reached | **Given** a recording reaches the size limit<br>**When** the captured recording reaches 2,000,000 bytes<br>**Then** Sajelly pauses recording, keeps the captured audio and offers Send and Restart without submitting it. |  |
| Duration limit reached | **Given** a recording reaches the captured audio duration limit<br>**When** the captured audio reaches 180 seconds<br>**Then** capture pauses, the existing audio is preserved, and Send and Restart are offered without automatically submitting anything. |  |

#### Restart confirmation

When the user chooses **Restart**, Sajelly warns that restarting discards the captured audio. **Cancel** keeps it. **Confirm Restart** discards it and starts a new recording.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Restart warning | **Given** the user selects Restart while captured audio exists<br>**When** Sajelly displays the warning<br>**Then** Sajelly tells the user that restarting discards the audio and waits for Confirm Restart or Cancel. |  |
| Restart cancelled | **Given** the Restart warning is displayed<br>**When** the user chooses Cancel<br>**Then** Sajelly keeps the recording without restarting or submitting it. |  |
| Restart confirmed | **Given** the Restart warning is displayed<br>**When** the user chooses Confirm Restart<br>**Then** Sajelly discards the recording and allows a new recording to begin. |  |

#### Processing and cancellation

In the first voice-entry slice, when the user sends a valid recording, Sajelly shows **Processing**, a loading indicator and **Cancel**. Other interactions are unavailable until processing finishes or the user cancels. On success, Sajelly shows the proposed note for review without saving a business record.

If the user cancels, Sajelly immediately abandons the request and discards the recording without asking for confirmation or offering recovery. It shows **"تم إلغاء الطلب وحذف التسجيل"** and returns to the ready-to-record state. It ignores later results from that request so they cannot create or update a draft or record.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Processing state | **Given** a valid recording is sent<br>**When** Sajelly starts processing<br>**Then** Sajelly shows a loading indicator and Cancel, and blocks other interactions. |  |
| Processing succeeds | **Given** processing succeeds without cancellation<br>**When** Sajelly receives the proposed note<br>**Then** Sajelly exits Processing and presents the note for review without saving a business record. |  |
| Cancel during processing | **Given** Sajelly is processing a recording<br>**When** the user selects Cancel<br>**Then** Sajelly abandons the request, discards the recording, shows "تم إلغاء الطلب وحذف التسجيل", and returns to the ready-to-record state without saving data. |  |
| Late result after cancel | **Given** the user has canceled a processing request<br>**When** Sajelly receives a result from that request<br>**Then** Sajelly ignores it and does not show or save its proposed details. |  |

### VOICE-006 — Recover from Recording and Processing Failures

**Product:** [ENTRY-001](../product_definition.md#entry-001).

**Requirement**

If upload or speech processing fails, Sajelly tells the user what failed. It keeps successfully uploaded recordings and understood information, and lets the user retry with the original recording when available.

Retrying the same submission does not create another draft. Sajelly keeps each result associated with its recording and intended draft. Late or retried results do not silently overwrite newer corrections or change a different draft.

Draft preservation and record history follow [DRAFT-006](drafts.md#draft-006--resume-unfinished-work) and [DRAFT-007](drafts.md#draft-007--preserve-record-history).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Speech not understood | **Given** speech cannot be understood<br>**When** Sajelly receives the result of speech processing<br>**Then** Sajelly asks the user to repeat it without inventing customer information. |  |
| Retry after a processing failure | **Given** a recording was uploaded successfully but processing failed<br>**When** the user retries<br>**Then** Sajelly can process the preserved recording without requiring a new one. |  |
| Retry after an upload failure | **Given** an upload fails while the original recording remains available<br>**When** the user retries<br>**Then** they can submit the same recording. |  |
| Retried submission | **Given** a submission has already created a draft<br>**When** the user retries the same submission<br>**Then** Sajelly does not create another draft. |  |
| Stale result after a correction | **Given** the initial recording states paid 3,000 EGP and the user later corrects it to 4,000 EGP<br>**When** Sajelly receives another processing result for the original recording<br>**Then** Sajelly keeps the newer correction. |  |
| Result for another draft | **Given** recording processing begins for draft A<br>**When** the user switches to draft B before processing completes<br>**Then** Sajelly keeps the result associated with draft A and does not change draft B. |  |
| Partial information kept | **Given** partial information was successfully preserved before a failure<br>**When** the user resumes the work<br>**Then** Sajelly makes the preserved information available. |  |
| Uncertain outcome reported | **Given** processing fails or its outcome is uncertain<br>**When** Sajelly reports the result<br>**Then** it does not claim successful processing. |  |
| Recording survives a restart | **Given** processing fails after a successful recording upload<br>**When** the Sajelly backend restarts<br>**Then** Sajelly makes the uploaded recording available for recovery. |  |

### VOICE-007 — Spoken Review and Feedback

**Product:** [ENTRY-002](../product_definition.md#entry-002), [ENTRY-004](../product_definition.md#entry-004).

**Requirement**

Users can review and correct customer information by speaking and listening without reading or typing.

Sajelly speaks when the user needs:

- Reading back the current customer and sale details.
- Explaining missing, invalid, or conflicting information.
- Asking clarification questions.
- Communicating recording and processing failures.
- Communicating confirmation outcomes.

The user can also read, type or ask Sajelly to repeat what it said.

In the first voice-entry review slice, Sajelly displays the proposed customer and sale details and offers a **short spoken summary** through **Play** and **Replay**. Sajelly plays it only when requested. After a spoken correction, the summary reflects the updated proposal.

Sajelly displays a missing detail as **«غير محدد»**.

In this slice, when the user selects **Confirm**, Sajelly acknowledges review without saving the note. It shows **«تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.»**, save nothing, and return to the ready-to-record state. This acknowledgement is not a confirmation under [DRAFT-005](drafts.md#draft-005--confirm-reviewed-draft).

Spoken interaction does not bypass the explicit confirmation rules in [DRAFT-005](drafts.md#draft-005--confirm-reviewed-draft).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Spoken review | **Given** a draft with customer and financial information<br>**When** the user requests spoken review<br>**Then** Sajelly reads back the current details without requiring the user to read the screen. |  |
| Note shown, no autoplay | **Given** Sajelly displays a proposed note in the first voice-entry slice<br>**When** Sajelly presents the note for review<br>**Then** the customer and sale details are visible and spoken playback does not start automatically. |  |
| Play and Replay | **Given** the proposed note is available<br>**When** the user selects Play or Replay<br>**Then** Sajelly plays the short spoken summary on request without modifying the note. |  |
| Summary after a correction | **Given** the user has corrected a proposed note<br>**When** they next select Play or Replay<br>**Then** the spoken summary reflects the corrected note, not an earlier version. |  |
| Detail not given | **Given** a recording that does not state a detail of the proposed note<br>**When** Sajelly displays the proposed note in the first voice-entry slice<br>**Then** Sajelly shows that detail as «غير محدد» without inventing a value. |  |
| Confirm acknowledged, nothing saved | **Given** a reviewed note in the first voice-entry slice<br>**When** the user taps Confirm<br>**Then** «تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.» is shown, nothing is saved, and the user returns to the ready-to-record state. |  |
| Missing last name asked by voice | **Given** a draft with a missing last name<br>**When** Sajelly identifies the issue<br>**Then** it asks for the missing information through speech. |  |
| Missing name supplied by voice | **Given** a user supplies the missing name through speech<br>**When** Sajelly understands the user's answer<br>**Then** Sajelly updates the draft and makes the revised information available for spoken review. |  |
| Repetition | **Given** the user requests repetition<br>**When** Sajelly responds<br>**Then** it repeats the relevant information without changing the draft. |  |
| Failure spoken | **Given** a recording or processing failure<br>**When** Sajelly communicates the failure<br>**Then** Sajelly offers spoken feedback without requiring the user to read an error message. |  |
| Explicit confirmation still needed | **Given** a user completes review and corrections through speech<br>**When** the draft is valid<br>**Then** it remains subject to explicit confirmation under DRAFT-005. |  |
| Speech cannot be delivered | **Given** spoken feedback cannot be delivered<br>**When** Sajelly attempts to speak to the user<br>**Then** Sajelly does not falsely indicate that the spoken interaction succeeded. |  |
