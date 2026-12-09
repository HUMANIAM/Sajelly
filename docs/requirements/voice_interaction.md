# Voice Interaction Requirements

These requirements define how Sajelly accepts speech, communicates with users, interprets corrections, resolves unclear information, and recovers from recording or processing failures.

Customer, sales, and draft rules are defined in their respective requirements. The term **draft** follows the definition in [Draft Requirements](drafts.md).

### VOICE-001 — Describe One Customer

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

**Requirement**

Sajelly shall allow users to record customer information and corrections directly through the application.

The following MVP constraints shall apply to both initial and correction recordings:

- Supported containers: Matroska, including WebM, containing decodable audio.
- Maximum duration: 180 seconds (3 minutes) of captured audio, inclusive, excluding paused time.
- Encoded recording size: 1 to 2,000,000 bytes (2 MB), inclusive.

Users shall be able to pause recording without discarding captured audio, then resume or send it. Reaching the 180-second limit or the size limit shall pause capture, preserve the audio, and offer Send or Restart; neither limit shall trigger automatic submission.

Before Restart discards an existing recording, Sajelly shall clearly explain that the captured audio will be lost and require an explicit choice to **Confirm Restart** or **Cancel**. Cancel shall retain the recording; Confirm Restart shall discard the previous audio and begin a new recording.

Sajelly shall explain rejected recordings in simple language and allow the user to provide a valid recording.

For the first voice-entry interaction slice, after Send, Sajelly shall display a blocking Processing state with a loading indicator and a Cancel action. Other interactions shall be unavailable until processing finishes or the user cancels. Successful processing shall present the proposed note for review; no business record is saved in this slice.

If the user cancels during processing, Sajelly shall abandon the current request, discard its recording, show **"تم إلغاء الطلب وحذف التسجيل"**, and return to the ready-to-record state. Any result arriving after cancellation shall be ignored and shall not create or update a draft or record. Cancellation requires no additional confirmation or recovery step.

**Acceptance Criteria**

For the following eight recording-validation scenarios, all other recording constraints are satisfied unless explicitly stated otherwise. If the invalid property makes another property impossible to establish (for example, an empty recording has no audio or duration to examine), that property need not be established for the rejection.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Supported format accepted | **Given** a recording in WebM or Matroska<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-001](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (WebM)<br>[TC-VOICE-005-002](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (Matroska) |
| Unsupported format rejected | **Given** a recording in a format other than WebM or Matroska<br>**When** submitted<br>**Then** Sajelly rejects it and explains that the user should record again. | [TC-VOICE-005-003](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (WAV)<br>[TC-VOICE-005-004](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (Ogg)<br>[TC-VOICE-005-005](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (the explanation) |
| Valid size accepted | **Given** an encoded recording of 1 to 2,000,000 bytes<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-006](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (exactly 2,000,000 bytes) |
| Invalid size rejected | **Given** an encoded recording of 0 bytes or more than 2,000,000 bytes<br>**When** submitted<br>**Then** Sajelly rejects it before decoding and explains why: it is empty, or it is over the size limit. | [TC-VOICE-005-007](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (0 bytes)<br>[TC-VOICE-005-008](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (2,000,001 bytes)<br>[TC-VOICE-005-009](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (the explanation for an empty recording)<br>[TC-VOICE-005-010](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (the explanation of the size limit) |
| Valid duration accepted | **Given** a recording with a positive captured audio duration below or equal to 180 seconds (excluding paused time)<br>**When** submitted<br>**Then** Sajelly accepts it for processing, including durations immediately below and exactly at 180 seconds. | [TC-VOICE-005-018](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (immediately below 180 seconds)<br>[TC-VOICE-005-015](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (exactly 180 seconds) |
| Invalid duration rejected | **Given** a recording with captured audio duration greater than 180 seconds (excluding paused time), including immediately above the limit<br>**When** submitted<br>**Then** Sajelly rejects it and explains the duration limit. | [TC-VOICE-005-019](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (immediately above 180 seconds)<br>[TC-VOICE-005-016](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (181 seconds)<br>[TC-VOICE-005-017](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (the explanation) |
| Decodable audio accepted | **Given** a recording with decodable audio containing samples<br>**When** submitted<br>**Then** Sajelly accepts it for processing. | [TC-VOICE-005-011](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (WebM with sound) |
| Undecodable audio rejected | **Given** a recording with invalid audio: cut off before its audio, an audio track without samples, or no audio track<br>**When** submitted<br>**Then** Sajelly rejects it before speech processing and explains that the user should record again. | [TC-VOICE-005-012](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (cut off)<br>[TC-VOICE-005-013](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (no samples)<br>[TC-VOICE-005-014](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (no audio track)<br>[TC-VOICE-005-005](../../backend/test/speech_entry/unit/test_recording_policy.py) · unit (the explanation) |
| Pause and resume | **Given** the user pauses an in-progress recording<br>**When** they choose Resume<br>**Then** recording continues with the previously captured audio intact. | — |
| Size limit reached | **Given** a recording reaches the size limit<br>**When** the limit is reached<br>**Then** capture pauses, the existing audio is preserved, and Send and Restart are offered without automatically submitting anything. | — |
| 180-second limit reached | **Given** a recording reaches 180 seconds of captured audio<br>**When** the limit is reached<br>**Then** capture pauses, the existing audio is preserved, and Send and Restart are offered without automatically submitting anything. | — |
| Send while paused | **Given** the recording is paused<br>**When** the user chooses Send<br>**Then** the captured audio is submitted without requiring Resume. | — |
| Restart warning | **Given** the user selects Restart while captured audio exists<br>**When** the warning is displayed<br>**Then** the user is informed that restarting will discard that audio and must explicitly choose Confirm Restart or Cancel. | — |
| Restart cancelled | **Given** the Restart warning is displayed<br>**When** the user chooses Cancel<br>**Then** the existing recording remains intact and is not restarted or submitted. | — |
| Restart confirmed | **Given** the Restart warning is displayed<br>**When** the user chooses Confirm Restart<br>**Then** the existing recording is discarded and a new recording can begin. | — |
| Correction recording | **Given** a correction recording<br>**When** submitted<br>**Then** the same format, size, duration and decodable audio rules apply as for an initial recording. | — |
| Processing state | **Given** a valid recording is sent<br>**When** Sajelly starts processing<br>**Then** a loading indicator and Cancel action are visible and other interactions are blocked. | — |
| Processing succeeds | **Given** processing succeeds without cancellation<br>**When** the proposed note is ready<br>**Then** Sajelly exits Processing and presents the note for review without saving a business record. | — |
| Cancel during processing | **Given** Sajelly is processing a recording<br>**When** the user selects Cancel<br>**Then** Sajelly abandons the request, discards the recording, shows "تم إلغاء الطلب وحذف التسجيل", and returns to the ready-to-record state without saving data. | — |
| Late result after cancel | **Given** the user has canceled a processing request<br>**When** a result from that request arrives afterward<br>**Then** Sajelly ignores it and does not show or save its proposed details. | — |
| Rejected recording reported | **Given** a rejected recording<br>**When** Sajelly reports the result<br>**Then** it does not claim successful submission. | — |

### VOICE-006 — Recover from Recording and Processing Failures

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