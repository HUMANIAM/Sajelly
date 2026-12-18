# Sajelly — Interaction Layer Architecture Handoff

**Status:** Reviewed on 2026-11-28 against the approved inputs: no architectural change is needed, and three design items go to the Designer. Signed off by the Contributor on 2026-11-30.  
**Inputs:** [Feature intent](../intent.md) · [Approved product scope](product.md) · [Analysis](analysis.md).  
**Review correction:** [Approved engineering communication intent](https://github.com/HUMANIAM/Zorba/blob/main/activities/doc/engineering-knowledge-and-communication/intent.md) (PR #91).

## Contribution

The [system architecture](../../../../docs/architecture/README.md) references the [Interaction Layer component architecture](../../../../docs/architecture/interaction_service.md). The component document describes the system; this handoff records the scope, rationale, review and remaining work.

The workshop owner needs to experience the voice-entry loop before investing in durable records and recovery. During review, the contributor narrowed processing to a blocking wait with Cancel/Discard, excluded VOICE-006 recovery, and clarified that playback is a short spoken summary separate from the structured note. We keep the full target intact rather than weaken its persistence and recovery contracts. The temporary Confirm action must not be confused with saving a record.

The first delivery uses one client and one backend, without a database, authentication, durable recording storage, recovery, or the persistent confirmation path. Reuse existing component boundaries rather than create services; temporary state is sufficient to evaluate the interaction. The broader architecture and its ADRs are not being approved or implemented by this change. Cancellation is an application guarantee, not a guarantee of external provider deletion or avoided charges.

**Review learning:** The original PR kept architecture only in the activity. The next revision moved it into project documentation but retained review status, delivery terminology and handoff commentary. The contributor clarified that project documentation describes the component itself, not the human–AI collaboration. Review status, delivery scope and open work belong in the activity and PR; the system architecture is a reference, not a second narrative about the activity.

## Architecture review

The [component architecture](../../../../docs/architecture/interaction_service.md) was checked against the approved [intent](../intent.md), [product scope](product.md), the requirements selected in the [analysis](analysis.md#applicable-requirements), and the decisions already settled for the slice: a single audio model with function calling, and a client–backend contract that carries a proposal identity and revision.

- **Coverage:** every in-scope requirement has an owning component. Recording limits and Processing ([VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)) belong to the client and Speech Workflow. Decoder behavior ([AUDIO-001](../../../../docs/requirements/audio_decoder.md#audio-001--decode-a-recording)) belongs to the audio decoder. Review, Play/Replay, missing details and the review-only Confirm ([VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback), [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details)) belong to the client, using the proposal revision. Spoken correction ([VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft)) belongs to Speech Workflow, the active proposal and the shared rules.
- **Provider:** one audio model that both interprets and speaks fits the Provider Adapters boundary; the [provider ADR](../../../../docs/architecture/adrs/voice-invocation/provider-boundaries.md) allows one provider to implement several capabilities.
- **Confirm:** the acknowledgement needs no backend operation and has no write authority, as the component architecture states.
- **Boundaries kept:** nothing in the slice needs durable storage, access control or a confirmation path, so the system architecture and its ADRs stay unchanged.

## Open items

| Owner | Finding / next action |
| --- | --- |
| Designer ([TASK-015](../README.md#-tasks)) | Cancellation must prevent a late result from modifying the proposal, but the agreed contract has no cancel operation: the backend sees only a closed request. Design how a correction that completes after the user cancelled is kept from replacing the revision the user sees. Answered in the [decision](../../../../docs/architecture/adrs/drafts/temporary-proposals.md). |
| Designer (TASK-015) | Decide how long the temporary proposal state lives after Confirm, after Cancel and when the user abandons the interaction, so the backend does not keep notes indefinitely. Answered in the [decision](../../../../docs/architecture/adrs/drafts/temporary-proposals.md). |
| Designer (TASK-015) | Decide how the backend establishes a WebM recording's duration before invoking the provider, so the 240-second limit is enforced on the server as well as by the client. Answered in the [decision](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md). |

## Next engineer — Designer

Use the [component responsibilities](https://github.com/HUMANIAM/Sajelly/blob/44623f915314c15d289d49fd8a4eed9d785634c9/docs/architecture/interaction-layer.md#responsibilities) and [component interactions](https://github.com/HUMANIAM/Sajelly/blob/44623f915314c15d289d49fd8a4eed9d785634c9/docs/architecture/interaction-layer.md#component-interactions) to define implementable contracts and state transitions. Concrete interfaces, temporary state placement, provider selection, summary synthesis timing and audio reuse remain design decisions. Use non-sensitive fixtures until data-handling safeguards are established. Follow the requirements selected in [analysis.md](analysis.md#applicable-requirements); do not design deferred persistence or recovery.

Review the architecture against those inputs and the target architecture. This is documentation work; runtime behavior has not been verified.
