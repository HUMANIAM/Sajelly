# Sajelly — Interaction Layer Architecture

## Purpose and references

The interaction layer manages spoken entry, review and correction of customer and sale information. It coordinates the client and backend to produce a reviewable, unconfirmed note.

- [System architecture](README.md)
- [System requirements](../requirements/system_requirements.md)
- [Provider boundaries](adrs/voice-invocation/provider-boundaries.md)

## Component structure

```mermaid
flowchart LR
    U[Workshop user] --> C[Client interaction]
    C <--> B[Speech Workflow]
    B <--> M[Audio decoder]
    B <--> P[Provider Adapters]
    P <--> E[External speech provider]
    B <--> D[Active proposal]
    D --> R[Customer and Sale Rules]
```

The interaction spans the client and backend application. Audio decoder and provider adapters belong to the backend; external speech providers are outside Sajelly. The active proposal is a logical state boundary, not a separate service.

## Responsibilities

| Component | Responsibility |
| --- | --- |
| Client interaction | Recording controls, request lifecycle, cancellation, structured review, playback and spoken correction. Tracks the active request and displayed proposal. |
| Speech Workflow | Owns recording policy and validates recordings before provider invocation; coordinates interpretation and returns structured customer and sale information with a matching spoken summary. |
| Audio decoder | Decodes recordings into the requested audio format, enforces the supplied duration constraint during decoding and reports violations. |
| Provider Adapters | Translate between application contracts and external interpretation and speech-generation interfaces. Providers have no authority to confirm business records. |
| Active proposal | Owns one unconfirmed customer and sale note and its revision for the interaction. Applies understood corrections through the applicable domain rules. |
| Customer and Sale Rules | Enforce the applicable [customer](../requirements/customers.md) and [sale](../requirements/sales.md) semantics. |

## Resource constraints

The backend shall bound the amount of decoded audio accumulated in memory during recording processing.

The Speech Workflow owns the recording constraints defined by [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information). It supplies the maximum duration and the required audio format to the audio decoder.

The audio decoder implements [AUDIO-001](../requirements/audio_decoder.md#audio-001--decode-a-recording). It translates the supplied duration and format into a decoded output bound and enforces it incrementally, before exceeding it. The Speech Workflow does not calculate the physical size of decoded audio. This bounds accumulated decoded audio per recording, not total process memory.

See [server-side recording checks](adrs/voice-invocation/server-side-recording-checks.md) for the decision and its trade-offs.

## Component interactions

- **Recording:** The client captures audio and submits it to the backend for interpretation ([VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information), [VOICE-001](../requirements/voice_interaction.md#voice-001--describe-one-customer)).
- **Processing and cancellation:** One processing request is active per interaction. Cancellation invalidates that request, discards its recording and temporary state, and prevents late results from modifying the proposal. The backend propagates cancellation to the provider where supported; the correctness of the interaction does not depend on external cancellation succeeding.
- **Review:** Structured data and the short spoken summary correspond to the same proposal revision. Playback is initiated by the client on user request and does not mutate the proposal ([DRAFT-002](../requirements/drafts.md#draft-002--review-proposed-details), [VOICE-007](../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)).
- **Correction:** Speech Workflow interprets a correction using the active proposal. The proposal boundary applies the intended changes and returns a revised note and matching summary. Unrelated values remain unchanged except dependent calculated values; ambiguous changes are not applied ([VOICE-003](../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft)).
- **Acknowledgement:** Accepting a reviewed note ends the interaction. This operation has no business-write authority; business confirmation belongs to the separate [Confirmation Service](README.md#4-components-and-responsibilities).

## State and boundaries

The recording, active request and proposal are temporary interaction state. The proposal revision identifies the information being reviewed and prevents delayed interpretation or speech output from replacing a newer version.

The interaction layer does not own durable storage, access control, saved-record retrieval, recovery or confirmed business records. These responsibilities belong to the corresponding components in the [system architecture](README.md#4-components-and-responsibilities). A provider response cannot authorize a business write, and a completed interaction is not evidence of a saved record.
