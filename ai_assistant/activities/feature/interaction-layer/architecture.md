# Sajelly — Interaction Layer Architecture

**Status:** Proposed — Architect review required  
**Input:** [Approved analysis](analysis.md) · [Approved product slice](product.md)  
**System context:** [Sajelly Speech Entry architecture](../../../../docs/architecture/README.md)  
**Requirements:** [System requirements index](../../../../docs/requirements/system_requirements.md)

## 1. Architectural scope

Realize one **record → process → review → correct → acknowledge** interaction for one customer, with user-controlled playback. Reuse the logical boundaries of Sajelly's existing Speech Entry architecture; implement only the responsibilities needed for this slice.

**Boundary:** No confirmed business writes, durable drafts, authentication, cross-session recovery, or saved-record retrieval. This is **not** an alternative architecture for the full product: the existing [Confirmation Service and persistence architecture](../../../../docs/architecture/README.md#4-components-and-responsibilities) remains the target for the broader [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) workflow.

## 2. Components and ownership

| Logical part | Responsibility in this slice | Boundary |
| --- | --- | --- |
| **Client interaction** | Own user-facing recording controls, warning before Restart, visible processing feedback, reviewed-note presentation, and Play/Replay/Correct/Acknowledge actions. | Never interprets ambiguous speech as authorization to confirm; never reports a business record as saved. |
| **Recording boundary** | Capture/accept one audio submission, enforce media constraints and distinguish Pause, Resume, Send, and confirmed Restart. | Check [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information). Restart cancellation preserves audio; Send alone submits it. |
| **Speech workflow** | Coordinate submission, speech interpretation, spoken correction, and readback preparation; return an outcome or explicit error. | Provider results are **proposals**, not authoritative customer facts or business writes. |
| **Provider adapters** | Interface with external speech/interpretation and speech synthesis capabilities. | Keep provider-specific formats and failures behind this boundary; reuse the existing [provider-boundaries proposal](../../../../docs/architecture/adrs/voice-invocation/provider-boundaries.md). |
| **Active interaction / draft state** | Hold the current unsaved proposed note, understood context, outstanding issues, and its current revision for the active interaction. | **Ephemeral** for this slice. Do not promise recovery across refresh, app close, or backend restart. |
| **Review and correction** | Present the latest proposal for both visual review and optional spoken playback; apply only unambiguous intended changes and retain unrelated data. | Same current proposal informs visual review and playback; stale processing or speech output must not replace the latest correction. |
| **Existing customer and sale rules** | Check/derive applicable customer and financial information for a proposal. | Keep domain rules centralized under [customer](../../../../docs/requirements/customers.md) and [sales](../../../../docs/requirements/sales.md) requirements; the model's guesses do not override them. |

These are **responsibility boundaries inside one application**, not a mandate for new services, processes, or one class per row. The Designer decides concrete components and contracts while preserving this ownership.

## 3. Collaboration and runtime behavior

1. **Capture:** Client records an entry. Recording boundary enforces [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information): 240 seconds of captured audio, independent of paused time, and the existing media size/format limits. At the limit, it pauses without submitting. A Restart request requires an explicit loss-of-audio warning and can be cancelled.
2. **Interpret:** Only Send submits. Speech workflow passes accepted audio through the speech adapter and produces a candidate note for one customer ([VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer)); it updates active draft state only when the result still belongs to the current interaction.
3. **Review:** Client displays the current proposal ([DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details)). On Play/Replay, the review responsibility obtains or reuses speech output corresponding to **that same proposal**, not an older revision ([VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)). No automatic playback.
4. **Correct:** A new spoken correction is interpreted against the current proposal and applied through its draft boundary. Unrelated details remain unchanged; an ambiguous correction does not silently change the proposal ([VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)). A successful correction supersedes the previous review and playback output.
5. **Acknowledge:** An explicit user action marks the current proposal **accepted in this interaction only**. It does **not** invoke persistent confirmation, call the full product's Confirmation Service, or claim successful saving.

## 4. Architectural invariants and failure boundaries

- **Single current proposal:** Every interpretation, correction, and readback outcome must belong to the active interaction and appropriate proposal revision. Late outputs must not overwrite newer user changes.
- **User authority:** Pause, Send, Restart, playback, and acknowledgement occur only after the corresponding user action; reaching the recording limit cannot auto-send.
- **No false success:** Processing failure and readback failure are reported as distinct outcomes; neither is represented as a saved business record.
- **Recoverability within this interaction:** Keep available unsent audio or reviewed details after a recoverable error so the user can retry when possible. Do **not** assume durability across process or application restarts; that belongs to the wider [VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) and [DRAFT-006](../../../../docs/requirements/drafts.md#draft-006--resume-unfinished-work) scope.

The existing [full-system architecture](../../../../docs/architecture/README.md) is a **proposed target**, not evidence that these components are implemented today. The repository currently provides a minimal backend health foundation; the Designer should not assume a working speech workflow exists.

## 5. Designer handoff

Design **only** the component contracts and state transitions needed to connect the responsibilities above. Focus on:

- Recording control and media validation, including the four-minute limit and confirmed Restart.
- Submission / processing result correlation, active proposal and revision ownership, and safe handling of late results.
- Review-data / spoken-audio agreement, Play/Replay behavior, and spoken correction without unrelated changes.
- An **acknowledgement-only** interaction boundary, clearly separate from future persistent confirmation.
- Observable error outcomes and retry paths; focused verification seams for the linked requirements.

Detailed transport schemas, routes, classes, concrete UI state machine, and provider selection belong to the **Designer**, not this architecture.

## 6. Open requirement decisions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| What precisely must be visible during processing, including a failed submission or delayed response? | System Analyst | Awaiting acceptance conditions under [VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures). |
| What exact events enable playback/replay, and what feedback is required if synthesized audio is unavailable? | System Analyst | Awaiting slice-specific conditions under [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback). |
| How should review-only acknowledgement be specified without changing [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft)'s persistent-confirmation meaning? | System Analyst | Awaiting authoritative requirement coverage. |

**Architecture DoD:** Responsibilities and boundaries are reviewable and traceable to existing requirements; the Designer can derive detailed contracts without adding storage or confirmation authority. **The three requirements questions above remain explicit prerequisites to final design sign-off**, not decisions the Designer may silently invent.
