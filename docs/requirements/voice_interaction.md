# Voice Interaction Requirements

These requirements define how Sajelly accepts speech, communicates with users, interprets corrections, resolves unclear information, and recovers from recording or processing failures.

Customer, sales, draft and [audio decoding](audio_decoder.md) rules are defined in their respective requirements. Voice interaction owns the application workflow, recording acceptance policy and user-facing outcomes. Speech understanding uses [SPEECH-MODEL-001](speech_model.md#speech-model-001--understand-speech) and speech generation uses [SPEECH-MODEL-002](speech_model.md#speech-model-002--generate-speech). The term **draft** follows the definition in [Draft Requirements](drafts.md).

### VOICE-001 — Describe One Customer

**Product:** [ENTRY-001](../product_definition.md#entry-001).

**Requirement**

Sajelly shall accept an initial recording describing exactly one customer and their associated products.

Sajelly shall interpret the recording and produce a draft containing the understood information, following [Customer Requirements](customers.md), [Sales Requirements](sales.md), and [Draft Requirements](drafts.md).

When a recording describes multiple customers, Sajelly shall ask the user to provide one customer's information at a time without combining their details.

Incomplete or uncertain information shall be handled according to [VOICE-004](#voice-004--resolve-incomplete-or-unclear-information).

Processing shall not create or modify confirmed business records.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| One customer, one product | **Given** a recording describing one customer with one product<br>**When** processing succeeds<br>**Then** the draft contains the understood customer, product, and financial information. | — |
| One customer, several products | **Given** a recording describing one customer with multiple products<br>**When** processing succeeds<br>**Then** all products remain associated with that customer's draft. | — |
| The four supplied recordings | **Given** each of the [four supplied recordings and expected customer records](../../product-backlog/data/voice_entry/audio_transcript.json)<br>**When** processing succeeds<br>**Then** the draft matches the approved structured expected output. | — |
| Several customers in one recording | **Given** a recording describing multiple customers<br>**When** Sajelly identifies more than one customer<br>**Then** it preserves the recording and asks the user to provide or clarify one customer at a time without merging their information. | — |
| Confirmed records untouched | **Given** a successfully processed recording<br>**When** the draft is created<br>**Then** confirmed business records remain unchanged. | — |

**Fixture verification note**

The supplied recordings remain the initial acceptance references.

Before claiming complete fixture verification, the expected outputs must explicitly define first, middle (when present), and last names and the identifying note (when present), consistent with CUST-001.

The acceptance data must also define how product descriptions are compared, including any permitted text normalization.

Do not infer these expected values independently during implementation or testing.

### VOICE-002 — Clarify Financial Information

**Product:** [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

When financial information is missing, invalid, or inconsistent according to [Sales Requirements](sales.md), Sajelly shall explain the issue and help the user resolve it through natural conversation.

Clarification shall follow the conversational behavior in [VOICE-004](#voice-004--resolve-incomplete-or-unclear-information).

Financial values shall not be guessed or silently adjusted.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| No initial payment | **Given** a recording without an initial payment<br>**When** Sajelly interprets it<br>**Then** it asks how much was paid as عربون without requiring the other details again. | — |
| An amount that breaks SALE-002 | **Given** a financial value that violates SALE-002<br>**When** validation reports the issue<br>**Then** Sajelly explains the problem and requests correction. | — |
| Stated remaining conflicts | **Given** total 15,000 EGP, paid 3,000 EGP, and spoken remaining 13,000 EGP<br>**When** Sajelly checks the amounts<br>**Then** it explains that the calculated remaining is 12,000 EGP and asks which amount should be corrected. | — |
| Unresolved inconsistency | **Given** an unresolved financial inconsistency<br>**When** the user has not clarified it<br>**Then** Sajelly preserves the provided information without treating the issue as resolved. | — |
| Corrected amounts | **Given** corrected financial information<br>**When** the correction is understood<br>**Then** the draft is updated according to DRAFT-003 and remains available for review. | — |

### VOICE-003 — Correct Through Voice or Typing

**Product:** [ENTRY-003](../product_definition.md#entry-003).

**Requirement**

Sajelly shall allow users to correct draft information through natural conversation or typing.

Voice shall be the primary interaction method; users shall not be required to type corrections.

Sajelly shall use the active conversation, selected draft, and information provided by the user to understand the intended correction.

- Accept natural references, including pronouns, when the intended target is unambiguous.
- Ask for clarification when the intended customer, draft, or requested change is ambiguous.
- Do not modify customer or sale information until the intended target and correction are unambiguous.
- Apply understood corrections according to [DRAFT-003](drafts.md#draft-003--apply-corrections-to-a-draft).

Conversational clarification shall follow VOICE-004.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Spoken payment correction | **Given** طارق حسين is the unambiguous active customer with total 15,000 EGP and paid 3,000 EGP<br>**When** the user says "هو دفع ٤ آلاف مش ٣"<br>**Then** paid becomes 4,000 EGP and remaining becomes 11,000 EGP while unrelated information remains unchanged. | — |
| Correction after resuming | **Given** a user resumes a selected draft in a new session<br>**When** they make an unambiguous correction<br>**Then** Sajelly uses that draft as context without requiring the customer's name again. | — |
| Pronoun with no customer | **Given** no unambiguous customer context<br>**When** the user makes a pronoun-only correction<br>**Then** Sajelly requests clarification without modifying customer or sale information. | — |
| Another name: clarify first | **Given** طارق حسين is active<br>**When** the user says "لا، محمد أحمد دفع ٤ آلاف" and the intended action is unclear<br>**Then** Sajelly asks whether the user means a different customer or intends to correct the active customer's name and payment. No changes are applied before clarification. | — |
| Typed correction | **Given** a typed correction changes one field<br>**When** it is applied<br>**Then** the draft changes according to DRAFT-003. | — |
| Spoken save instruction | **Given** a spoken instruction to save a record<br>**When** Sajelly interprets it<br>**Then** it does not trigger confirmation, according to DRAFT-005. | — |

### VOICE-004 — Resolve Incomplete or Unclear Information

**Product:** [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

When information is missing, unclear, or ambiguous, Sajelly shall help users complete it through natural conversation or typing.

Sajelly shall:

- Preserve information already understood.
- Identify information requiring clarification.
- Ask short, clear questions, normally addressing one unresolved issue at a time.
- Avoid repeating questions already answered.
- Never invent missing information or silently resolve uncertainties.

Financial clarification shall follow [VOICE-002](#voice-002--clarify-financial-information).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Missing last name | **Given** a recording provides a first name but not a last name<br>**When** Sajelly processes it<br>**Then** it preserves the first name and asks for the missing last name. | — |
| Partly understood speech | **Given** partially understood speech<br>**When** Sajelly presents the result<br>**Then** known information is preserved and the unresolved information is identified. | — |
| Missing information supplied | **Given** a user supplies missing information<br>**When** Sajelly processes it<br>**Then** the draft incorporates the new information without losing unrelated details. | — |
| Ambiguous value | **Given** an ambiguous value<br>**When** the intended value cannot be determined safely<br>**Then** Sajelly requests clarification instead of guessing. | — |
| Nothing left to clarify | **Given** all required information is present, unambiguous, valid, and free of unresolved issues<br>**When** Sajelly evaluates the draft<br>**Then** it does not request unnecessary clarification. | — |
| All issues resolved | **Given** all issues are resolved<br>**When** the draft is updated<br>**Then** it remains available for review without automatic confirmation. | — |

### VOICE-005 — Record Customer Information

**Product:** [ENTRY-001](../product_definition.md#entry-001), [ENTRY-005](../product_definition.md#entry-005).

Users can record customer information and corrections directly in Sajelly.

#### Recording acceptance and rejection

Only recordings that pass these checks may proceed to speech processing. When a scenario tests one condition, assume the others hold wherever they can be checked. A failed check is enough to reject a recording even if some properties cannot be established.

##### Check the encoded size

Before decoding, check that the recording is at least 1 byte and at most 2,000,000 bytes (2 MB).

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Valid size accepted | **Given** a recording within the permitted encoded size range<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-009](../../backend/test/speech_entry/unit/test_service.py) · unit |
| Invalid size rejected | **Given** a recording outside the permitted encoded size range<br>**When** submitted<br>**Then** Sajelly rejects it before decoding and explains why: it is empty, or it is over the size limit. | [TC-VOICE-005-010](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-011](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-012](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-013](../../backend/test/speech_entry/unit/test_service.py) · unit |

##### Decode the audio and check its duration

Ask [AUDIO-001 — Decode a Recording](audio_decoder.md#audio-001--decode-a-recording) to decode the recording into the format the Speech Model requests. Supply a limit of 180 seconds (3 minutes). The recording must yield audio samples with a positive duration at or below that limit. Exclude paused time.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Decodable audio accepted | **Given** a recording containing decodable audio samples<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Undecodable audio rejected | **Given** a recording without decodable audio samples<br>**When** submitted<br>**Then** Sajelly rejects it before speech processing and explains that the user should record again. | [TC-VOICE-005-008](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-018](../../backend/test/speech_entry/unit/test_service.py) · unit |
| Valid duration accepted | **Given** a recording within the permitted captured audio duration<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-014](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Invalid duration rejected | **Given** a recording exceeding the permitted captured audio duration<br>**When** submitted<br>**Then** Sajelly rejects it and explains the duration limit. | [TC-VOICE-005-015](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-016](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-017](../../backend/test/speech_entry/integration/test_service_media.py) · integration |

##### Check the source container

Once decoding succeeds, check the source container reported by the decoder. It must be Matroska, including WebM.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Supported format accepted | **Given** a recording in a supported container<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_service.py) · unit; [TC-VOICE-005-003](../../backend/test/speech_entry/integration/test_service_media.py), [TC-VOICE-005-004](../../backend/test/speech_entry/integration/test_service_media.py) · integration |
| Unsupported format rejected | **Given** a recording in an unsupported container<br>**When** submitted<br>**Then** Sajelly rejects it and explains that the user should record again. | [TC-VOICE-005-005](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-006](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-007](../../backend/test/speech_entry/unit/test_service.py), [TC-VOICE-005-008](../../backend/test/speech_entry/unit/test_service.py) · unit |

##### Handle corrections and explain rejections

Use the same checks for a correction as for an initial recording. If decoding fails, report the corresponding recording rejection. Explain each rejection in simple language and let the user provide another recording.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Correction recording | **Given** a correction recording<br>**When** submitted<br>**Then** the same format, size, duration and decodable audio rules apply as for an initial recording. | — |
| Rejected recording reported | **Given** a rejected recording<br>**When** Sajelly reports the result<br>**Then** it does not claim successful submission. | — |

#### Recording controls and limits

Pausing keeps the captured audio. The user can resume or send it while paused. At either the size or duration limit, capture pauses automatically and keeps the audio. Sajelly offers **Send** or **Restart** and waits for the user's choice.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Pause and resume | **Given** the user pauses an in-progress recording<br>**When** they choose Resume<br>**Then** recording continues with the previously captured audio intact. | — |
| Send while paused | **Given** the recording is paused<br>**When** the user chooses Send<br>**Then** the captured audio is submitted without requiring Resume. | — |
| Size limit reached | **Given** a recording reaches the size limit<br>**When** the limit is reached<br>**Then** capture pauses, the existing audio is preserved, and Send and Restart are offered without automatically submitting anything. | — |
| Duration limit reached | **Given** a recording reaches the captured audio duration limit<br>**When** the limit is reached<br>**Then** capture pauses, the existing audio is preserved, and Send and Restart are offered without automatically submitting anything. | — |

#### Restart confirmation

When the user chooses **Restart**, explain that restarting will discard the captured audio. Require an explicit choice. **Cancel** keeps the recording. **Confirm Restart** discards it and starts a new recording.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Restart warning | **Given** the user selects Restart while captured audio exists<br>**When** the warning is displayed<br>**Then** the user is informed that restarting will discard that audio and must explicitly choose Confirm Restart or Cancel. | — |
| Restart cancelled | **Given** the Restart warning is displayed<br>**When** the user chooses Cancel<br>**Then** the existing recording remains intact and is not restarted or submitted. | — |
| Restart confirmed | **Given** the Restart warning is displayed<br>**When** the user chooses Confirm Restart<br>**Then** the existing recording is discarded and a new recording can begin. | — |

#### Processing and cancellation

In the first voice-entry slice, sending a valid recording opens a blocking **Processing** state. Show a loading indicator and **Cancel**. Block other interactions until processing finishes or the user cancels. On success, present the proposed note for review without saving a business record.

If the user cancels, abandon the request, discard the recording, show **"تم إلغاء الطلب وحذف التسجيل"**, and return to the ready-to-record state. Cancellation takes effect immediately without further confirmation or recovery. Ignore any later result from that request so it cannot create or update a draft or record.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Processing state | **Given** a valid recording is sent<br>**When** Sajelly starts processing<br>**Then** a loading indicator and Cancel action are visible and other interactions are blocked. | — |
| Processing succeeds | **Given** processing succeeds without cancellation<br>**When** the proposed note is ready<br>**Then** Sajelly exits Processing and presents the note for review without saving a business record. | — |
| Cancel during processing | **Given** Sajelly is processing a recording<br>**When** the user selects Cancel<br>**Then** Sajelly abandons the request, discards the recording, shows "تم إلغاء الطلب وحذف التسجيل", and returns to the ready-to-record state without saving data. | — |
| Late result after cancel | **Given** the user has canceled a processing request<br>**When** a result from that request arrives afterward<br>**Then** Sajelly ignores it and does not show or save its proposed details. | — |

### VOICE-006 — Recover from Recording and Processing Failures

**Product:** [ENTRY-001](../product_definition.md#entry-001).

**Requirement**

Sajelly shall help users recover from recording upload and speech-processing failures without unnecessarily losing their work.

- Preserve successfully uploaded recordings when processing fails.
- Allow retry using the original recording when available.
- Preserve successfully extracted information.
- Retrying the same submission shall not create duplicate drafts.
- Processing results shall remain associated with the recording and intended draft.
- Late or retried processing results shall not silently overwrite newer draft corrections or modify a different draft.
- Communicate failures clearly without reporting false success.

Draft preservation and record history follow [DRAFT-006](drafts.md#draft-006--resume-unfinished-work) and [DRAFT-007](drafts.md#draft-007--preserve-record-history).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Speech not understood | **Given** speech cannot be understood<br>**When** processing completes<br>**Then** Sajelly asks the user to repeat it without inventing customer information. | — |
| Retry after a processing failure | **Given** a recording was uploaded successfully but processing failed<br>**When** the user retries<br>**Then** Sajelly can process the preserved recording without requiring a new one. | — |
| Retry after an upload failure | **Given** an upload fails while the original recording remains available<br>**When** the user retries<br>**Then** they can submit the same recording. | — |
| Retried submission | **Given** a submission has already created a draft<br>**When** the same submission is retried<br>**Then** no duplicate draft is created. | — |
| Stale result after a correction | **Given** the initial recording states paid 3,000 EGP and the user later corrects it to 4,000 EGP<br>**When** the original recording finishes processing again<br>**Then** its stale result does not overwrite the newer correction. | — |
| Result for another draft | **Given** recording processing begins for draft A<br>**When** the user switches to draft B before processing completes<br>**Then** the result remains associated with draft A and does not modify draft B. | — |
| Partial information kept | **Given** partial information was successfully preserved before a failure<br>**When** the user resumes the work<br>**Then** the preserved information remains available. | — |
| Uncertain outcome reported | **Given** processing fails or its outcome is uncertain<br>**When** Sajelly reports the result<br>**Then** it does not claim successful processing. | — |
| Recording survives a restart | **Given** processing fails after a successful recording upload<br>**When** the backend restarts<br>**Then** the uploaded recording remains available for recovery. | — |

### VOICE-007 — Spoken Review and Feedback

**Product:** [ENTRY-002](../product_definition.md#entry-002), [ENTRY-004](../product_definition.md#entry-004).

**Requirement**

Sajelly shall allow users to review and correct customer information without requiring them to read or type.

Sajelly shall provide spoken interaction for:

- Reading back the current customer and sale details.
- Explaining missing, invalid, or conflicting information.
- Asking clarification questions.
- Communicating recording and processing failures.
- Communicating confirmation outcomes.

Visual presentation and typing shall remain available as alternatives.

Users shall be able to request repetition of spoken information.

For the first voice-entry review slice, Sajelly shall display the proposed customer and sale details as structured information and offer a **short spoken summary** through user-initiated Play and Replay. Playback shall not start automatically. After a spoken correction, the summary shall reflect the updated proposal.

In that slice, a detail the user did not provide shall be displayed as **«غير محدد»** rather than invented.

The slice's Confirm action acknowledges the reviewed note without saving it. Sajelly shall show **«تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.»**, save nothing, and return to the ready-to-record state. This acknowledgement is not a confirmation under [DRAFT-005](drafts.md#draft-005--confirm-reviewed-draft).

Spoken interaction shall not bypass the explicit confirmation rules in [DRAFT-005](drafts.md#draft-005--confirm-reviewed-draft).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Spoken review | **Given** a draft with customer and financial information<br>**When** the user requests spoken review<br>**Then** Sajelly reads back the current details without requiring the user to read the screen. | — |
| Note shown, no autoplay | **Given** Sajelly displays a proposed note in the first voice-entry slice<br>**When** the note becomes available for review<br>**Then** the customer and sale details are visible and spoken playback does not start automatically. | — |
| Play and Replay | **Given** the proposed note is available<br>**When** the user selects Play or Replay<br>**Then** Sajelly plays the short spoken summary on request without modifying the note. | — |
| Summary after a correction | **Given** the user has corrected a proposed note<br>**When** they next select Play or Replay<br>**Then** the spoken summary reflects the corrected note, not an earlier version. | — |
| Detail not given | **Given** a recording that does not state a detail of the proposed note<br>**When** the note is displayed in the first voice-entry slice<br>**Then** that detail is shown as «غير محدد» and no value is invented. | — |
| Confirm acknowledged, nothing saved | **Given** a reviewed note in the first voice-entry slice<br>**When** the user taps Confirm<br>**Then** «تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.» is shown, nothing is saved, and the user returns to the ready-to-record state. | — |
| Missing last name asked by voice | **Given** a draft with a missing last name<br>**When** Sajelly identifies the issue<br>**Then** it asks for the missing information through speech. | — |
| Missing name supplied by voice | **Given** a user supplies the missing name through speech<br>**When** the response is understood<br>**Then** Sajelly updates the draft and makes the revised information available for spoken review. | — |
| Repetition | **Given** the user requests repetition<br>**When** Sajelly responds<br>**Then** it repeats the relevant information without changing the draft. | — |
| Failure spoken | **Given** a recording or processing failure<br>**When** Sajelly communicates the failure<br>**Then** spoken feedback is available without requiring the user to read an error message. | — |
| Explicit confirmation still needed | **Given** a user completes review and corrections through speech<br>**When** the draft is valid<br>**Then** it remains subject to explicit confirmation under DRAFT-005. | — |
| Speech cannot be delivered | **Given** spoken feedback cannot be delivered<br>**When** the failure occurs<br>**Then** Sajelly does not falsely indicate that the spoken interaction succeeded. | — |