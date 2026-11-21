# Speech Entry — backend intent and handover

**Status:** In review

## Intent

Ibrahim wants to implement Sajelly's backend speech slice, using voice instead
of notebook images. One recording describes one customer. The user reviews
the proposed customer details, corrects them by voice or typing, and confirms
with a green button before the record is saved.

Speech is the next product slice because the earlier notebook-image trial
required substantial interpretation and review effort. The aim is to get
feedback on the complete speech-entry and confirmation experience sooner.

| Handover field | Captured intent |
| --- | --- |
| Activity ID | `EPIC-002-speech-entry-intent` |
| Title | Deliver the backend for speech-first new-customer entry |
| Type | `feature` |
| Goal | Support recording, proposed customer details, corrections, draft resumption, explicit confirmation, and saving through the backend. |
| Reason | Validate a useful voice-first customer-entry experience before returning to notebook-image interpretation. |
| Product references | [Speech Entry product needs](../../../../docs/product_definition.md#speech-entry), detailed below. |
| Constraints | Backend-only scope. This handover and the product needs incorporate the review decisions; runtime implementation remains separate. Keep Sajelly self-contained. |
| Next specialist | [System Analyst](../../../roles/analysis.md), working with Ibrahim on testable speech requirements. |
| Requested work | Compare the existing backend with this intent, clarify the open product boundaries, and define the expected behavior needed to begin design and implementation. Engineering decisions and deliverables belong to the receiving specialist. |

## Category

`feature`

## Expected outcome

The backend supports a complete speech-entry flow for one customer per
recording, including customers with multiple products. It returns structured
details suitable for an editable form, accepts typed and spoken corrections,
preserves unfinished work, and saves the reviewed record only after the user
confirms with the green button. Replacing an identified saved entry requires
reviewing its existing details and explicitly choosing overwrite or cancel.

The four supplied audio examples and user-confirmed expected outputs provide
concrete acceptance references. They are not evidence that the backend already
recognizes speech correctly.

## Scope

Include backend support for these agreed product needs:

- [SPEECH-001](../../../../docs/product_definition.md#speech-001--describe-one-new-customer):
  one customer per initial recording, with one or more products together.
- [SPEECH-002](../../../../docs/product_definition.md#speech-002--review-structured-customer-details):
  first and second names, products, total, and initial payment are required;
  middle name and identifying note are optional. Use whole EGP up to 100,000,
  with 0 < paid <= total and remaining calculated as total minus paid.
- [SPEECH-003](../../../../docs/product_definition.md#speech-003--correct-by-voice-or-typing):
  contextual voice corrections and typing; accept pronouns for a clear target,
  clarify ambiguity, preserve customer identity on rename, and change only
  stated fields and dependent balance calculations.
- [SPEECH-004](../../../../docs/product_definition.md#speech-004--resolve-incomplete-or-invalid-details):
  partial proposals with missing or unclear details flagged; no invented values;
  saving blocked until required details are resolved; Paid greater than zero.
- [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-with-the-green-button):
  confirmation and saving through the green button, never through voice.
- [SPEECH-006](../../../../docs/product_definition.md#speech-006--identify-customers-and-confirm-replacements):
  distinct customers may share names. Associate records with customer identity;
  distinguish them by the combined name fields and optional identifying note.
  Identical identifying information prompts update or further identification,
  not duplicate creation. Show existing details before explicit overwrite or cancellation.
- [SPEECH-007](../../../../docs/product_definition.md#speech-007--resume-unfinished-entries):
  resume the latest draft across sessions and restarts; retain audio, correction
  history, and confirmed details indefinitely for the MVP.

Scope is backend only. Exclude notebook processing, multiple customers per
recording, voice confirmation, accounts, passwords, and roles. Trusted users use
individual revocable access keys. Each entry belongs to its creator; only that
owner may view, change, resume, or confirm it and access its recordings, history,
and saved details. Changes and confirmations are attributable to the key used.
Saved-entry replacement is included only after review of existing details and
explicit overwrite confirmation. Multiple devices and tabs are supported; an
intervening saved change requires showing the latest details and renewing the
owner's overwrite/cancel choice before replacement.
Recordings are captured through Sajelly as WebM up to three minutes and 25 MB.

The [notebook discovery](../../../../product-backlog/epics/EPIC-001-notebook-import/discovery.md)
supplies prior learning, not an approved speech contract. Do not automatically
carry over its search, rejection, history, identity, or financial rules beyond
what this interview established.

## Completion conditions

These describe future verification of the backend activity, not checks already
performed or authorization to add test code:

- Process the four supplied recordings through the real speech path and compare
  all proposed customer fields with their expected outputs. Distinguish real
  speech-provider execution from substituted responses.
- Demonstrate reviewing a proposal, typed correction, and a voice correction
  naming the customer. A paid-amount correction recalculates the remaining
  balance and leaves unstated details unchanged. A pronoun may identify the
  active customer when context is clear; ambiguous targets require clarification.
- Demonstrate a partial proposal with specific missing or unclear details,
  completion of those details, and saving blocked while required issues remain.
  Paid equal to zero cannot be saved.
- Demonstrate distinct customers with identical names, clarification of multiple
  matches, and explicit overwrite/cancellation for a selected existing entry.
- Demonstrate that recording or correcting speech never confirms a record.
  The explicit confirmation action saves the current reviewed details, and
  a failed save does not report success.
- Close and reopen the application flow and demonstrate that an unfinished
  entry, its recording, and its corrections remain available. Verify durable
  retrieval through the backend, including after a backend restart.
- Record what was exercised, what passed, and any verification limits. Backend
  verification does not claim that a browser form or green button was built.

## Open questions

None outstanding from the current review and follow-up discussion. The
[requirements](../../../../docs/system_requirements.md#22-speech-entry-sp)
record separate single/multiple-product scenarios, selection-based customer
context, owner-only access, and renewed confirmation after an intervening save.
These clarify the [review decisions](https://github.com/HUMANIAM/WebAcademy/pull/44#pullrequestreview-5987653744)
alongside the financial, recovery, and retention rules.

## References

- [Speech product definition](../../../../docs/product_definition.md#speech-entry)
  owns the product needs captured from this interview.
- [User data and expected outputs](../../../../product-backlog/data/voice_entry/audio_transcript.json)
  contains four synthetic, user-confirmed examples. Each audio path is relative
  to that manifest, and all four WebM recordings are present.
- [Notebook discovery handover](../../../../product-backlog/epics/EPIC-001-notebook-import/discovery.md)
  explains the speech-first priority and retains earlier discoveries.
- [Existing system requirements](../../../../docs/system_requirements.md) remain
  engineering context; this intent does not edit them or turn notebook
  requirements into speech requirements.
- [Intent Engineer role](../../../roles/intent_clarification.md) and
  [Engineering Activity contract](../../../roles/engineering_activity.md)
  define this document's responsibility and boundaries.

## Changeset intentions

| PR slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Speech intent and product definition | Capture the interview as a backend handover and add traceable speech product needs. | none; the audio fixtures are already merged | Confirm scope, contributor confirmation, draft persistence, field-preserving corrections, customer identification, explicit replacement, and unresolved review questions. |

The original intent/product slice is already published. The current analysis
review also aligns this handover and the product definition with the reviewer
decisions. No implementation, design artifacts, or test code is introduced.

Reviewer handover:

- **PR summary:** Capture the speech-backend intent and corresponding product
  needs from Ibrahim's interview.
- **Rationale:** Establish shared expected behavior while keeping unmade product
  decisions visible and engineering choices with the next specialist.
- **Depends On:** none.
- **Changed-file notes:** This intent gives the System Analyst the backend scope,
  acceptance examples, and open questions. The product definition gives product
  and engineering reviewers stable speech needs while retaining deferred
  Notebook Import. Neither document assumes the notebook contract applies to
  speech unchanged.
- **Verification:** Review against the interview, verify requirement links and
  source references, and validate the fixture manifest and relative audio paths.
  No speech runtime behavior is changed by this documentation PR. Independent
  engineering review remains pending.
