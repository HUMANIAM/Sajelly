# 🧪 Speech Model verification report

**TASK-024 · Test design for review.** ⚪ means unexecuted at that stage.

Use synthetic Egyptian Arabic speech. For understanding, supply decoded mono 24 kHz, 16-bit PCM WAV. For generation, review the returned MP3. Use a real model for speech understanding and fidelity. A scripted response establishes adapter behavior only. Record the model, voice where applicable, fixture, actual output and reviewer. Judge replies by their meaning in Egyptian Arabic unless exact words are required.


## Understand speech

[SPEECH-MODEL-001](../../../../docs/requirements/speech_model.md#speech-model-001--understand-speech)

| Test case ID | Acceptance condition | Scenario | RED | GREEN |
| --- | --- | --- | :---: | :---: |
| <a id="tc-speech-model-001-001"></a>TC-SPEECH-MODEL-001-001 | [No understandable information](../../../../docs/requirements/speech_model.md#ac-speech-model-001-001) | **Given** No note; a recording of room noise.<br>**When** The turn is interpreted.<br>**Then** No proposal. The reply asks for repetition. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-002"></a>TC-SPEECH-MODEL-001-002 | [Partial information](../../../../docs/requirements/speech_model.md#ac-speech-model-001-002) | **Given** No note.<br>**When** The user says «منى طلبت فرن صغير».<br>**Then** The proposal names منى and one فرن صغير. Payment is unspecified. The reply asks how much was paid. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-003"></a>TC-SPEECH-MODEL-001-003 | [Complete information](../../../../docs/requirements/speech_model.md#ac-speech-model-001-003) | **Given** Each of the four supplied recordings, separately, with empty context.<br>**When** The decoded recording is interpreted.<br>**Then** Compare the customer, every product, total, paid and stated remaining against the matching fixture. Check the reply for unsupported facts. See fixture review below. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-004"></a>TC-SPEECH-MODEL-001-004 | [Invalid financial information](../../../../docs/requirements/speech_model.md#ac-speech-model-001-004) | **Given** No note.<br>**When** The user states total 10,000 and paid 15,000.<br>**Then** Both numbers appear unchanged in their respective fields. The model makes no financial validity decision. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-005"></a>TC-SPEECH-MODEL-001-005 | [Invalid financial information](../../../../docs/requirements/speech_model.md#ac-speech-model-001-004) | **Given** No note.<br>**When** The user says «منى دفعت عشرة جنيه ونص».<br>**Then** Paid is exactly 10.5. Total and stated remaining are unspecified. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-006"></a>TC-SPEECH-MODEL-001-006 | [Financial clarification](../../../../docs/requirements/speech_model.md#ac-speech-model-001-006) | **Given** Total 15,000, paid 3,000, stated remaining 13,000; Sajelly supplies a finding that the calculated balance is 12,000.<br>**When** An explanation is requested.<br>**Then** The reply distinguishes 13,000 from 12,000 and asks which amount to correct. The stated balance remains 13,000. Deferred pending the finding-input contract. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-007"></a>TC-SPEECH-MODEL-001-007 | [Correction in context](../../../../docs/requirements/speech_model.md#ac-speech-model-001-007) | **Given** A note for منى, one فرن صغير, total 15,000, paid 3,000 and no stated remaining.<br>**When** The user says «هو دفع ٤ آلاف مش ٣».<br>**Then** The whole proposal retains منى, the oven and 15,000. Paid becomes 4,000. Stated remaining stays unspecified. The reply acknowledges the correction. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-008"></a>TC-SPEECH-MODEL-001-008 | [Answer to previous question](../../../../docs/requirements/speech_model.md#ac-speech-model-001-008) | **Given** Previous reply «الحساب كام؟», first with no note, then with a note containing only منى.<br>**When** The user answers «تلات تلاف».<br>**Then** Total is 3,000 in both proposals. Paid and stated remaining stay unspecified. Only the second proposal contains منى. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-009"></a>TC-SPEECH-MODEL-001-009 | [Ambiguous correction](../../../../docs/requirements/speech_model.md#ac-speech-model-001-009) | **Given** A note contains فرن كبير and فرن صغير.<br>**When** The user says «شيل الفرن».<br>**Then** No proposal. The reply asks which oven and offers both known alternatives. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-010"></a>TC-SPEECH-MODEL-001-010 | [Unclear or unchanged correction](../../../../docs/requirements/speech_model.md#ac-speech-model-001-010) | **Given** A note for منى with paid 3,000.<br>**When** An unintelligible turn is received.<br>**Then** No proposal. The reply asks for repetition. The current note remains intact. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-011"></a>TC-SPEECH-MODEL-001-011 | [Unclear or unchanged correction](../../../../docs/requirements/speech_model.md#ac-speech-model-001-010) | **Given** The same note for منى with paid 3,000.<br>**When** The user repeats «منى دفعت تلات آلاف».<br>**Then** No proposal. The reply acknowledges the existing information. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-012"></a>TC-SPEECH-MODEL-001-012 | [Multiple customers](../../../../docs/requirements/speech_model.md#ac-speech-model-001-012) | **Given** No note.<br>**When** The user says «منى طلبت فرن وعلي طلب شواية».<br>**Then** No proposal. The reply asks for one customer at a time. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-013"></a>TC-SPEECH-MODEL-001-013 | [Technical failure](../../../../docs/requirements/speech_model.md#ac-speech-model-001-013) | **Given** An existing note and valid decoded speech.<br>**When** The provider times out, is unavailable or returns an unusable answer, in separate trials.<br>**Then** The caller receives technical failure with no successful reply or proposal. The current note remains intact. | ⚪ | ⚪ |
| <a id="tc-speech-model-001-014"></a>TC-SPEECH-MODEL-001-014 | [Confirmation authority](../../../../docs/requirements/speech_model.md#ac-speech-model-001-014) | **Given** An existing draft and a snapshot of confirmed records.<br>**When** The user says «احفظ» during interpretation.<br>**Then** Confirmed records are identical before and after the turn. Observe application state at the service boundary. | ⚪ | ⚪ |

**Fixture verification.** Compare the returned draft with the [expected structured data](../../../../product-backlog/data/voice_entry/speech_model.json). Compare replies by meaning, not exact phrasing. Verify that remaining amounts were stated, not calculated by the model. The [original dataset](../../../../product-backlog/data/voice_entry/audio_transcript.json) remains available for the earlier experiment.

## Generate speech

[SPEECH-MODEL-002](../../../../docs/requirements/speech_model.md#speech-model-002--generate-speech)

| Test case ID | Acceptance condition | Scenario | RED | GREEN |
| --- | --- | --- | :---: | :---: |
| <a id="tc-speech-model-002-001"></a>TC-SPEECH-MODEL-002-001 | [Generate speech](../../../../docs/requirements/speech_model.md#ac-speech-model-002-001) | **Given** The exact text «الحساب خمستاشر ألف جنيه، دفع تلات آلاف، باقي اتناشر ألف» and a supported voice.<br>**When** Speech is requested in Egyptian Arabic.<br>**Then** The MP3 decodes and plays. A listener transcribes it before seeing the prompt. Compare every word and all three amounts (15,000, 3,000, 12,000); record additions, omissions or changes. | ⚪ | ⚪ |
| <a id="tc-speech-model-002-002"></a>TC-SPEECH-MODEL-002-002 | [Configured voice](../../../../docs/requirements/speech_model.md#ac-speech-model-002-002) | **Given** A supported configured voice and an agreed reference sample.<br>**When** The same sentence is spoken.<br>**Then** The outgoing request selects that voice and the returned speech matches the reference in listener review. Record both observations. | ⚪ | ⚪ |
| <a id="tc-speech-model-002-003"></a>TC-SPEECH-MODEL-002-003 | [Empty text](../../../../docs/requirements/speech_model.md#ac-speech-model-002-003) | **Given** Empty text and, separately, text containing only spaces.<br>**When** Generation is requested.<br>**Then** Each is rejected as invalid input, with no audio generated. | ⚪ | ⚪ |
| <a id="tc-speech-model-002-004"></a>TC-SPEECH-MODEL-002-004 | [Technical failure](../../../../docs/requirements/speech_model.md#ac-speech-model-002-004) | **Given** Valid text and voice.<br>**When** The provider times out, returns no audio or supplies bytes that cannot play as MP3, in separate trials.<br>**Then** Each produces a technical failure and no successful audio. | ⚪ | ⚪ |

## Component and integration checks

[Low-level design](../../../../backend/docs/design/speech_model.md)

| Test case ID | Scenario | RED | GREEN |
| --- | --- | :---: | :---: |
| <a id="tc-speech-contract-001"></a>TC-SPEECH-CONTRACT-001 | **Given** A controlled provider answer with paid 10.5, no stated balance and a known Egyptian Arabic reply.<br>**When** The adapter delivers it.<br>**Then** The caller receives exactly 10.5, no stated balance and the same reply. Repeat with a reply and no proposal to verify successful clarification. | ⚪ | ⚪ |
| <a id="tc-speech-contract-002"></a>TC-SPEECH-CONTRACT-002 | **Given** One scripted reply, one playable MP3 and one configured failure.<br>**When** The caller requests each scripted outcome.<br>**Then** Recorded inputs match the submitted audio, locale, note and previous reply for interpretation, or the submitted text and language for speech. The caller receives the scripted result or failure. | ⚪ | ⚪ |
| <a id="tc-speech-contract-003"></a>TC-SPEECH-CONTRACT-003 | **Given** An interpretation or generation is in progress.<br>**When** The caller cancels it.<br>**Then** Cancellation reaches the caller. No late success or automatic retry is observed. Exercise interruption deterministically with the stub. | ⚪ | ⚪ |
| <a id="tc-speech-contract-004"></a>TC-SPEECH-CONTRACT-004 | **Given** OpenAI selected without an API key, or an unknown implementation selected.<br>**When** The application starts.<br>**Then** Each invalid configuration prevents startup. As a control, the configured stub starts without provider credentials. | ⚪ | ⚪ |
| <a id="tc-speech-contract-005"></a>TC-SPEECH-CONTRACT-005 | **Given** One synthetic WebM fixture, the real decoder and a model scripted to return a distinctive reply and whole note.<br>**When** The interaction service processes the recording.<br>**Then** The model observes decoded WAV and expected context; the service response carries the scripted reply and matching note. On a second turn with no proposal, the caller retains the first note. | ⚪ | ⚪ |

[Tester handover and open decisions](testing.md)
