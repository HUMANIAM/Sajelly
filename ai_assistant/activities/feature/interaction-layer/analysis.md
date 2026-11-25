# Sajelly — Interaction Layer: System Analysis Handoff

**Status:** Proposed for review  
**Source:** [Approved slice product scope](product.md)  
**Requirements entry point:** [Sajelly system requirements](../../../../docs/requirements/system_requirements.md)  
**Audience:** Architect, Tester, and subsequent engineering roles

## What this slice needs to realize

Deliver the first **voice entry → review → correction → acknowledgement** interaction for one workshop customer at a time.

The owner speaks in Egyptian Arabic; the application lets them control recording and submission, indicates processing, presents a readable ledger note, provides user-initiated playback, accepts a spoken correction, and allows explicit acknowledgement of the reviewed note. **This is not yet a saved business record.** The broader product still requires persistence on confirmation; [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) remains the authority for that later capability.

This document only identifies applicable requirements, coverage boundaries, changes, and questions. **It does not restate or override requirements.** Their authoritative text and acceptance conditions live under [`docs/requirements/`](../../../../docs/requirements/system_requirements.md).

## Requirement coverage and realization

| Slice responsibility | Authoritative requirement IDs | Coverage / handoff note |
| --- | --- | --- |
| Accept one spoken customer entry | [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer) | Use only the one-customer entry path; the wider data rules remain at their owning requirements |
| Capture and submit recorded audio | [VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information) | Includes Pause, Resume, Send, four minutes of captured audio, limit handling, and confirmed Restart |
| Show processing and recover from failure | [VOICE-006](../../../../docs/requirements/voice_interaction.md#voice-006--recover-from-recording-and-processing-failures) | Current requirement covers failure/retry; **explicit visible processing-state acceptance is not yet specified** |
| Present a ledger note for review | [DRAFT-002](../../../../docs/requirements/drafts.md#draft-002--review-proposed-details) | Present the currently understood customer, products, and payments; see question about exact presentation |
| Play/replay response on request | [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback) | Spoken review/repetition exists; **user-triggered, non-automatic playback conditions need explicit coverage** |
| Apply spoken corrections | [VOICE-003](../../../../docs/requirements/voice_interaction.md#voice-003--correct-through-voice-or-typing), [DRAFT-003](../../../../docs/requirements/drafts.md#draft-003--apply-corrections-to-a-draft) | In-session spoken corrections only; keep unrelated information unchanged |
| User acknowledges accurate reviewed note | [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-customer-details) and [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft) | The slice's acknowledgement **must not call the persistence behavior of DRAFT-005** or report saved status; see boundary question below |

**Referenced, not redefined:** customer and financial semantics stay in [customer](../../../../docs/requirements/customers.md) and [sales](../../../../docs/requirements/sales.md) requirements; unresolved speech follows [VOICE-004](../../../../docs/requirements/voice_interaction.md#voice-004--resolve-incomplete-or-unclear-information) where relevant.

## Authoritative requirements changed for this slice

- **[VOICE-005](../../../../docs/requirements/voice_interaction.md#voice-005--record-customer-information):** Updated in the parent analysis PR to **240 seconds of captured audio**, Pause/Resume/Send, automatic pause at the limit with Send/Restart, and an explicit warning and user confirmation before discarding audio. The recording format and size constraints remain authoritative there.
- **[DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft):** **Unchanged.** It governs persistence of confirmed business records in the broader product. The first interaction does not implement that persistence.
- **Still requiring requirement-level work before architectural sign-off:** explicit processing-state behavior, user-initiated playback, and the review-only acknowledgement boundary. Any new acceptance conditions belong in their **existing owning requirement files**, not in this handoff.

## Out of scope and dependencies

No durable customer or sale records, retrieval, cross-session draft recovery, access control, existing-customer replacement, image-to-text, or full incomplete/invalid-data workflow. Typing-based correction is deferred by the approved [product scope](product.md), even though the broader requirements support it. Do not promise those behaviors in this slice or remove their existing requirements.

The [intent](intent.md) includes a manual-edit interaction and a two-tap Record/Send gesture, whereas the approved [product scope](product.md) specifies spoken correction and explicit Pause/Resume/Send controls. This difference needs product clarification before the Architect treats either detailed UI behavior as settled.

## Questions requiring decisions

| Question | Ask whom? | Answer |
| --- | --- | --- |
| Does the approved product scope supersede intent.md for **typed/manual editing** and the Record/Send control sequence, or should either be restored to this slice? | Product Engineer | |
| What exact information must the first reviewed note display, especially the individual payments and ordering described in intent.md? | Product Engineer | |
| Should the review-only Confirm action be introduced as a separate testable interaction behavior while DRAFT-005 keeps its persistent-confirmation meaning? | System Analyst, in consultation with Product Engineer | |
| Where should visible processing-state and user-triggered playback acceptance conditions be added within the existing VOICE requirements? | System Analyst | |

## Autonomous-mode working assumptions

These are **planning assumptions, not approved requirements or product decisions**. An autonomous engineer may investigate or prepare a proposal using them but must not silently finalize behavior that depends on an unanswered question.

- Work only within the approved first-slice scope; do not add persistence, customer search, authentication, or new product capabilities to make the demo easier.
- Keep current requirement IDs and authoritative definitions. Link to requirements instead of copying rules or inventing slice-local requirement IDs.
- Treat the approved product document as the current scope baseline; **flag contradictions** with intent.md rather than rewriting either source.
- Plan tests against the current requirement acceptance conditions; propose missing criteria in the correct owning file for review.
- Do not choose UI details, architecture, service interfaces, or technology on behalf of another owner. Escalate blocking product ambiguities to the Product Engineer.

## Architect handoff and completion

The Architect can examine the linked requirements for behavior, constraints, failure/retry paths, and acceptance conditions, then select the system boundaries and interactions needed to realize **only the approved slice**.

**Analysis DoD:** The coverage table and requirement links are checked; missing acceptance conditions are resolved in authoritative files; the product/intent conflicts above have an owner-approved answer; deferred behavior is explicit; and no architecturally blocking requirement ambiguity remains.

**Current outcome:** This handoff is ready for review, **not yet an unconditional design approval**. No implementation or runtime verification is claimed.
