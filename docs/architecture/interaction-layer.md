# Sajelly — Interaction Layer Architecture

## Purpose and references

The interaction layer manages spoken entry, review and correction of customer and sale information. It coordinates the client and backend to produce a reviewable, unconfirmed note.

- [System architecture](README.md)
- [System requirements](../requirements/system_requirements.md)
- [Provider boundaries](adrs/voice-invocation/provider-boundaries.md)
- [Speech Model requirements](../requirements/speech_model.md)
- [One Speech Model understands and speaks](adrs/voice-invocation/single-audio-model.md)

## Component structure

```mermaid
flowchart TB
    U[Workshop user] --> C[Client interaction]
    subgraph Backend[Sajelly backend]
        B[Speech Workflow]
        M[Audio Decoder]
        D[Active proposal / interaction state]
        R[Customer and Sale Rules]
        subgraph Model[Speech Model]
            P[Provider-neutral boundary]
            A[OpenAI adapter]
            S[Scripted stub]
            P -. implemented by .-> A
            P -. implemented by .-> S
        end
        B <--> M
        B <--> P
        B <--> D
        D --> R
    end
    C <--> B
    A <--> E[External speech provider]

```

The Speech Model is a backend capability, not a separate service. The Speech Workflow uses its provider-neutral boundary; one implementation is selected by application composition. The OpenAI adapter calls the external provider; the scripted stub returns predefined responses without a provider. The active proposal is a logical state boundary, not a separate service.

## Responsibilities

| Component | Responsibility |
| --- | --- |
| Client interaction | Recording controls, request lifecycle, cancellation, structured review, playback and spoken correction. Tracks the active request and displayed proposal. |
| Speech Workflow | Owns recording policy and validates recordings before provider invocation; supplies conversation context, coordinates interpretation, applies successful outcomes through the proposal boundary, and requests speech only when needed. |
| Audio decoder | Decodes recordings into the requested audio format, enforces the supplied duration constraint during decoding and reports violations. |
| Speech Model | Understand decoded speech, using supplied context, and speak supplied text. Return a reply and optional whole proposed note. Hide provider protocols and report technical failure separately from clarification. Own no interaction state or business authority. |
| Active proposal | Owns the current unconfirmed note (when one exists), previous successful reply and revision for the interaction. Retains the note when no new proposal is returned. Applies understood corrections through the applicable domain rules. |
| Customer and Sale Rules | Enforce the applicable [customer](../requirements/customers.md) and [sale](../requirements/sales.md) semantics. |

## Speech Model interactions

```mermaid
sequenceDiagram
    participant W as Speech Workflow
    participant D as Audio Decoder
    participant M as Speech Model
    participant S as Active proposal
    W->>D: Decode accepted recording within supplied limit
    D-->>W: WAV
    W->>S: Read current note and previous reply, if available
    S-->>W: Conversation context
    W->>M: Understand WAV with context and locale
    alt Usable model result
        M-->>W: Reply + optional whole proposed note
        W->>S: Retain reply; apply proposal if present and current
        S-->>W: Current note and reply
    else Technical failure
        M-->>W: Failure
        Note over W,S: Current note and last successful reply unchanged
    end
    opt User requests playback
        W->>M: Speak supplied text
        M-->>W: Playable audio or technical failure
    end
```

- **Understand** ([SPEECH-MODEL-001](../requirements/speech_model.md#speech-model-001--understand-speech)): the decoder supplies WAV; the caller provides the language, currency, current note and previous reply as available. An understood partial or financially invalid note is still a usable proposal. The model preserves stated information, including fractional and conflicting amounts; Sajelly owns financial validation and calculation. A clarification without a proposal retains the current note, including when none exists.
- **Generate** ([SPEECH-MODEL-002](../requirements/speech_model.md#speech-model-002--generate-speech)): speak supplied non-empty text in the intended language with a configured supported voice, without rephrasing or adding information. Playback does not change the note. Invalid input and unusable provider audio are not successful output.

The full clarification workflow may supply Sajelly's validation findings to the Speech Model for explanation; realizing that workflow is deferred. The model has no authority to save or confirm records.

## Resource constraints

The backend shall bound the amount of decoded audio accumulated in memory during recording processing.

The Speech Workflow owns the recording constraints defined by [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information). It supplies the maximum duration and the required audio format to the audio decoder.

The audio decoder implements [AUDIO-001](../requirements/audio_decoder.md#audio-001--decode-a-recording). It translates the supplied duration and format into a decoded output bound and enforces it incrementally, before exceeding it. The Speech Workflow does not calculate the physical size of decoded audio. This bounds accumulated decoded audio per recording, not total process memory.

See [server-side recording checks](adrs/voice-invocation/server-side-recording-checks.md) for the decision and its trade-offs.

## Component interactions

- **Recording:** The client captures audio and submits it to the backend for interpretation ([VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information), [VOICE-001](../requirements/voice_interaction.md#voice-001--describe-one-customer)).
- **Processing and cancellation:** One processing request is active per interaction. Cancellation invalidates that request and prevents late results from modifying the proposal. The backend propagates cancellation to the provider where supported; the correctness of the interaction does not depend on external cancellation succeeding.
- **Review:** Structured data and the short spoken summary correspond to the same proposal revision. Playback is initiated by the client on user request and does not mutate the proposal ([DRAFT-002](../requirements/drafts.md#draft-002--review-proposed-details), [VOICE-007](../requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)).
- **Correction:** Speech Workflow supplies the current note and previous reply to the Speech Model. The proposal boundary applies an understood whole note when present and retains the current note otherwise; the reply may request clarification. Unrelated values remain unchanged except dependent calculated values; ambiguous changes are not applied ([VOICE-003](../requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../requirements/drafts.md#draft-003--apply-corrections-to-a-draft)).
- **Acknowledgement:** Accepting a reviewed note ends the interaction. This operation has no business-write authority; business confirmation belongs to the separate [Confirmation Service](README.md#4-components-and-responsibilities).

## State and boundaries

The recording, active request and proposal are temporary interaction state. The proposal revision identifies the information being reviewed and prevents delayed interpretation or speech output from replacing a newer version.

The interaction layer does not own durable storage, access control, saved-record retrieval, recovery or confirmed business records. These responsibilities belong to the corresponding components in the [system architecture](README.md#4-components-and-responsibilities). A provider response cannot authorize a business write, and a completed interaction is not evidence of a saved record.
