# Sajelly — Voice Entry and Review (First Slice)

**Status:** Approved 
**Creation Date:** 2026-11-25  
**Authoritative product definition:** [Sajelly Speech Entry](../../../../docs/product_definition.md#speech-entry)

## Purpose

First delivery slice: enable a workshop owner to enter and review a spoken customer order/payment note without requiring another person to write it down. The broader user problem, users, principles, and capabilities remain defined in the product definition linked above.

## Product capability coverage

| Existing product ID | Included in this slice | Deferred from this slice |
| --- | --- | --- |
| [SPEECH-001](../../../../docs/product_definition.md#speech-001--describe-one-customer) | Speak a new entry for one customer | — |
| [SPEECH-002](../../../../docs/product_definition.md#speech-002--review-customer-details) | Review readable details and hear/replay Sajelly's response | Review of saved records |
| [SPEECH-003](../../../../docs/product_definition.md#speech-003--correct-by-voice-or-typing) | Correct by speaking, keeping unrelated details | Typing-based correction is not in this agreed slice |
| [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-customer-details) | Review and acknowledge the proposed note (interaction demonstration only) | The product goal remains to **persist confirmed records** using [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft); saving is not implemented in this slice |
| [SPEECH-004](../../../../docs/product_definition.md#speech-004--resolve-incomplete-or-invalid-details) | — | Full incomplete/invalid-details workflow |
| [SPEECH-006](../../../../docs/product_definition.md#speech-006--identify-customers-and-confirm-replacements) | — | Finding customers and replacing saved details |
| [SPEECH-007](../../../../docs/product_definition.md#speech-007--resume-unfinished-work) | — | Persistence, recovery, or resumption across sessions |

The table selects existing capabilities; it does **not** redefine their product meaning or claim that any capability has shipped.

## First-slice decisions

- **Recording:** Record in natural Egyptian Arabic. **Pause** preserves the captured audio; the user can **Resume** or **Send**. Pause is not submission.
- **Duration:** Up to **four minutes of recorded audio** (paused time does not count). On reaching the limit, automatically pause and offer **Send** or **Restart**. Never send automatically. Preserve the recording while the user decides.
- **Response:** After Send, show a waiting/processing state. Then display the proposed ledger note in a human-readable form, with **Play / Replay** on user request rather than automatic playback.
- **Review:** Allow spoken correction, re-review, or **Confirm**. In this slice, confirmation is acknowledgement of accuracy only and must never claim persistence. The **product goal** is to save confirmed records later under [DRAFT-005](../../../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft); this experiment does not change or replace that authoritative requirement.
- **Notebook:** Any handwritten content is read aloud by a person. Direct image/handwriting recognition is out of this slice.

## Completion from the user's perspective

The workshop owner can record an entry, pause and resume, send it, receive and replay Sajelly's response, correct an error, and confirm the result without needing someone to write for them. A four-minute recording is never sent or lost automatically.

## Product decision — Restart confirmation

**Approved by the Product Engineer:** Before discarding an existing recording, Sajelly must clearly explain that restarting will remove the captured audio and ask the user to confirm. The user can cancel and keep the recording, or explicitly confirm to discard it and begin a fresh recording.

## Review

Sign off: Ibrahim
