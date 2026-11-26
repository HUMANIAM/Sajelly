# Sajelly — Interaction Layer Architecture

**Status:** Proposed — Architect review  
**Inputs:** [Approved product scope](product.md) · [Updated analysis (PR #81)](https://github.com/HUMANIAM/WebAcademy/pull/81) · [System requirements](../../../../docs/requirements/system_requirements.md)  
**System context:** [Speech Entry target architecture](../../../../docs/architecture/README.md)

## 1. Architectural decision

Deliver one **record → process → review → spoken correction → acknowledge** interaction for one customer, using **one client and one backend**. Reuse the existing logical Speech Entry boundaries; keep the active note **temporary**. Do not implement database writes, durable drafts/audio, authentication, saved-record retrieval, or recovery across restarts for this demonstration.

**Scope:** [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) owns recording, the blocking processing state, and Cancel/Discard. [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) owns the optional short spoken summary. **[VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) is not implemented in this slice**: no retry workflow, durable upload preservation, or recovery mechanism. [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) remains the future persistent-confirmation contract.

## 2. Responsibilities and boundaries

| Logical responsibility | Ownership |
| --- | --- |
| **Client interaction** | Capture audio; expose Pause/Resume/Send, confirmed Restart, Processing/Cancel, review, Play/Replay, spoken correction and Confirm. Show results and temporary notification; never claim data was saved. |
| **Speech workflow (backend)** | Accept a submitted recording, request interpretation for one customer, apply spoken corrections against the active proposal, and return updated structured details and a short-summary representation. No business writes. |
| **Provider boundary (backend)** | Isolate speech interpretation and spoken-summary audio generation from the workflow. External results are proposals, never permission to save. One provider may supply both capabilities. |
| **Active proposal** | Hold the current unsaved customer/sale details and revision for this interaction only. The latest proposal is the source for both visible review and playback; no cross-session guarantees. |
| **Customer/sale rules** | Reuse the existing domain validation and calculation rules when constructing or updating the proposal, without duplicating them here. |

These are **logical responsibilities**, not separate deployments or a mandate for one class per row. The Designer chooses concrete contracts and state placement within these boundaries.

## 3. Essential interactions

1. **Record:** The client captures audio subject to [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information). Pause does not submit. At the recording limit, stop capture without auto-send. Restart with existing audio requires an explicit warning; declining Restart keeps the audio.
2. **Send and process:** Send starts one processing request and a **blocking loading state with Cancel**. Other interactions are disabled until a result or cancellation. The backend returns a proposed note for this interaction, not a saved record.
3. **Cancel processing:** Cancel abandons the request, discards the captured audio, shows **«تم إلغاء الطلب وحذف التسجيل»**, and returns to Ready. The client invalidates the canceled request immediately and ignores any late result. Actual provider cancellation is best-effort; ignoring the result is mandatory. No recovery or retry is offered.
4. **Review and play:** The client displays structured customer/product/payment details ([DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details)). Play/Replay produces **a short spoken summary** only on demand; never autoplay. Its content corresponds to the **current** proposal ([VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)).
5. **Correct:** A spoken correction changes only identified fields of the active proposal ([VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)). The updated proposal replaces the prior review and summary; an earlier result must not overwrite it.
6. **Confirm:** The user explicitly acknowledges the reviewed proposal. Show the approved temporary message: **«تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.»** Return to Ready. **Do not invoke the future Confirmation Service, persist data, or report a save.**

## 4. Designer handoff

Specify only the contracts and transitions needed for these responsibilities: recording lifecycle and limits; one active request with cancellation/late-result rejection; in-session proposal and correction revision; structured review plus current short-summary playback; and review-only Confirm.

**Excluded from design:** VOICE-006 recovery/retries, persistent draft/history, authentication, typed correction, saved-customer lookup/replacement, and the full invalid-details clarification workflow. Failure reporting must not falsely claim success, but no durable recovery path is in scope.

**One remaining requirements follow-up:** The Analyst must add the agreed **Confirm placeholder with no save** as an acceptance condition in its authoritative owning requirement. This handoff records the approved product decision but does not replace that requirement. No new product question is required.

**Architecture DoD:** Designer can assign concrete component contracts and verify Record/Send, Cancel/Discard, Review/Play, Correct, and Confirm without adding excluded responsibilities. This is a proposal for review, not evidence of a working implementation.
