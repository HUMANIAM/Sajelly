# Sajelly — Interaction Layer Analysis

**Status:** Approved
**Product:** [Approved product scope](product.md)  
**Requirements:** [System requirements index](../../../../docs/requirements/system_requirements.md)

## 1. What the Architect needs to realize

Design the first voice-entry interaction: recording, processing, reviewing, correcting, and acknowledging a customer ledger note.

This slice does not persist business records. Persistence remains part of the broader product under [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft).

## 2. Applicable requirements

| Responsibility | Requirements |
| --- | --- |
| Speech entry and recording | [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer), [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) |
| Processing and failure recovery | [VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) |
| Review and playback | [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details), [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) |
| Spoken correction | [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft) |
| Confirmation and persistence boundary | [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-customer-details), [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) |

The authoritative definitions and acceptance conditions remain in [`docs/requirements/`](../../../../docs/requirements/system_requirements.md).

## 3. Requirements changes

- **[VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) — Updated:** Four-minute recording limit, Pause/Resume/Send, and confirmed Restart.
- **[VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) — To complete:** Explicit processing-state behavior.
- **[VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) — To complete:** User-initiated playback and replay.
- **Review acknowledgement — To specify:** Explicitly accepting the reviewed note without saving it. Preserve [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft)'s existing persistence contract.

## 4. Open questions

No additional product questions are currently identified as blocking. Missing system acceptance conditions above are the System Analyst's responsibility to resolve in their authoritative files.

## 5. Handover

The Architect shall use the linked requirements to define responsibilities, boundaries, interactions, and failure handling.
