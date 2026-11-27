# Sajelly — Interaction Layer Analysis

**Status:** Approved product scope; confirmation requirement update pending  
**Product:** [Approved product scope](product.md)  
**Requirements:** [System requirements index](../../../../docs/requirements/system_requirements.md)

## What the Architect needs to realize

Design one **record → process → review → spoken correction → acknowledge** interaction for one customer. **No persistent business records** in this slice.

## Applicable requirements

| Responsibility | Authoritative requirements |
| --- | --- |
| One customer voice entry | [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer) |
| Recording, processing state, and Cancel/Discard | [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) |
| On-screen review and user-triggered short-summary playback | [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details), [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) |
| Spoken correction | [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft) |
| Review-only acknowledgement | [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-customer-details); [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) is a **deferred persistence boundary**, not in-scope implementation |

## Changes and exclusions

- **[VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information)** now covers the blocking Processing state, user cancellation, discard notification, and ignoring late results.
- **[VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback)** now covers structured visual review and user-initiated Play/Replay of the short spoken summary.
- **[VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures)** is **out of scope**: do not implement its retry, recovery, durable recording preservation, or other broader failure-recovery behavior in this slice.
- Persistence under **[DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft)**, saved-record retrieval, cross-session recovery, and typed correction are deferred.

## Remaining requirement work and handoff

The Product Engineer approved a **placeholder response after Confirm, with no save**. The System Analyst must put its acceptance condition in the appropriate authoritative requirement before final design sign-off, without weakening DRAFT-005.

**Architect / Designer:** Use only the linked in-scope requirement behavior to define responsibilities, interactions, and test seams. Do not infer recovery or persistence from the broader system requirements. No runtime implementation is claimed.
