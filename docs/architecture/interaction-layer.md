# Sajelly — Interaction Layer Architecture

**Status:** Proposed for engineer review; not implemented or verified.

This is the first delivery profile of the [Speech Entry target architecture](README.md). The target owns the full system structure and component responsibilities; this profile defines which boundaries are realized first and how they collaborate without persistence. Behavior and acceptance conditions remain in the [system requirements](../requirements/system_requirements.md).

## System structure

One client and one backend application communicate with external speech/language providers through backend-owned adapters. The first slice uses temporary state only. No database, durable recording storage, authentication service or persistent confirmation path is required for this demonstration.

```mermaid
flowchart LR
    U[Workshop user] --> C[Client interaction]
    C <--> B[Backend: Speech Workflow]
    B <--> P[Provider Adapters]
    P <--> E[External speech provider]
    B <--> D[Temporary proposal]
    B --> R[Customer and Sale Rules]
```

The diagram represents logical responsibilities, not separate deployments, classes or a prescribed API. Reuse the target [component boundaries](README.md#4-components-and-responsibilities) and [provider boundary](adrs/voice-invocation/provider-boundaries.md); durable submission/retry requirements in that ADR apply to the later target, not this profile.

## Responsibility allocation

| Boundary | Responsibility in the first slice |
| --- | --- |
| Client interaction | Own recording controls, the visible processing state and cancellation, structured review, playback, correction and explicit review acknowledgement. Enforce capture limits; identify the active request and displayed proposal so outdated results cannot affect the interaction. |
| Backend API and Speech Workflow | Validate submitted media before provider invocation; interpret the initial recording or correction using the current proposal as context; return structured results and a matching short spoken-summary representation. Correlate processing outcomes with the active request. |
| Provider Adapters | Isolate provider-specific audio/interpretation/synthesis contracts and failures. Provider results are proposals and cannot save business records. |
| Temporary proposal (Draft Service responsibility) | Own one current unconfirmed proposal and its revision within the active interaction. Apply only intended, unambiguous corrections, using applicable customer/sale rules. No durable draft or history. |
| Customer and Sale Rules | Reuse applicable [customer](../requirements/customers.md) and [sales](../requirements/sales.md) semantics; do not duplicate rules in the client or provider. |

The Designer chooses concrete interfaces, state placement and transport. Temporary state has one logical owner; it need not be a separate service or database. No persistence or Confirmation Service invocation is permitted.

## Runtime collaboration

- **Capture and submit:** The client manages recording according to [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information). Send starts a single active processing request; the backend validates the submission, coordinates the provider and returns a proposal ([VOICE-001](../requirements/voice_interaction.md#voice-001--describe-one-customer)). No automatic submission or business write.
- **Cancel:** The client invalidates the request immediately, discards its active interaction and recording, and presents the outcome specified by VOICE-005. The backend abandons the request and discards temporary results/state for the canceled interaction; no late result can recreate or change the proposal. Propagate cancellation to the provider where supported; correctness does not depend on provider cancellation succeeding. This is application cancellation, not a guarantee of third-party deletion or avoided provider charges.
- **Review and playback:** The workflow returns a structured proposal and a short-summary representation tied to the same revision. The client displays the proposal and plays the current summary only on user request ([DRAFT-002](../requirements/drafts.md#draft-002--review-proposed-details), [VOICE-007](../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)). The Designer chooses when to synthesize and how to reuse audio; no earlier revision may be presented as current.
- **Correct:** Submit spoken correction with the active proposal context. Apply only intended changes through the temporary proposal boundary, then return a revised review and matching summary ([VOICE-003](../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft)). Unrelated values remain unchanged except applicable derived values; ambiguous changes are not silently applied.
- **Acknowledge:** The explicit review action is an interaction-only completion path, isolated from the future [Confirmation Service](README.md#4-components-and-responsibilities). It shows the temporary no-save outcome and returns to Ready. It does not implement [DRAFT-005](../requirements/drafts.md#draft-005--confirm-reviewed-draft). The exact acceptance condition remains with the System Analyst.

Failure outcomes must not be represented as success. No retry/recovery workflow under [VOICE-006](../requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures), durable history, saved-record retrieval, typed correction, or full clarification workflow is realized here.

## Decisions and rationale

Reuse the target client/backend and provider boundaries rather than introduce another architecture or new services. A temporary proposal and single active request are sufficient to evaluate the voice interaction without implementing storage, access control or recovery. This avoids premature infrastructure while retaining a clear path to the target Draft Service and Confirmation Service.

Cancellation and revision association remain necessary even without persistence: a late provider result or old spoken summary would otherwise misrepresent what the user is reviewing. Separate interaction acknowledgement from business confirmation so a future persistence feature can introduce the real commit path without giving the speech workflow write authority.

The Designer should derive concrete recording/request lifecycle, cancellation, proposal/correction and review/audio contracts from these boundaries. Provider selection, schemas and implementation details remain open for detailed design. Use non-sensitive test data until access and data-handling safeguards are established.
