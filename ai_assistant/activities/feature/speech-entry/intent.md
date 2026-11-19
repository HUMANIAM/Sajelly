# Speech Entry — backend intent and handover

**Status:** Captured from Ibrahim's interview; submitted for engineering review.

## Intent

Ibrahim wants to implement Sajelly's backend speech slice, using voice instead
of notebook images. One recording describes a new customer. The user reviews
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
| Constraints | Backend implementation is the intended delivery scope. This changeset captures intent and product needs only. Keep Sajelly self-contained. |
| Next specialist | [System Analyst](../../../roles/analysis.md), working with Ibrahim on testable speech requirements. |
| Requested work | Compare the existing backend with this intent, clarify the open product boundaries, and define the expected behavior needed to begin design and implementation. Engineering decisions and deliverables belong to the receiving specialist. |

## Category

`feature`

## Expected outcome

The backend supports a complete speech-entry flow for one new customer per
recording, including customers with multiple products. It returns structured
details suitable for an editable form, accepts typed and spoken corrections,
preserves unfinished work, and saves the reviewed record only after the user
confirms with the green button.

The four supplied audio examples and user-confirmed expected outputs provide
concrete acceptance references. They are not evidence that the backend already
recognizes speech correctly.

## Scope

Include backend support for these agreed product needs:

- [SPEECH-001](../../../../docs/product_definition.md#speech-001--describe-one-new-customer):
  one new customer per initial recording, with one or more products together.
- [SPEECH-002](../../../../docs/product_definition.md#speech-002--review-structured-customer-details):
  name, products, total, paid amount, calculated remaining balance, and Egyptian
  pounds; name, products, total, and paid amount are required.
- [SPEECH-003](../../../../docs/product_definition.md#speech-003--correct-by-voice-or-typing):
  voice-first corrections with typing also supported; spoken corrections must
  explicitly name the customer. Only stated fields and dependent balance
  calculations change.
- [SPEECH-004](../../../../docs/product_definition.md#speech-004--resolve-incomplete-or-invalid-details):
  partial proposals with missing or unclear details flagged; no invented values;
  saving blocked until required details are resolved; Paid greater than zero.
- [SPEECH-005](../../../../docs/product_definition.md#speech-005--confirm-with-the-green-button):
  confirmation and saving through the green button, never through voice.
- [SPEECH-006](../../../../docs/product_definition.md#speech-006--block-an-existing-customer-name):
  saving blocked when the name matches an already saved customer.
- [SPEECH-007](../../../../docs/product_definition.md#speech-007--resume-unfinished-entries):
  unfinished entries, recordings, and corrections available after reopening.

Exclude frontend or mobile implementation, notebook-image processing, updates
to saved customer records, multiple customers in one recording, and voice
confirmation. The form and green button describe the user experience the
backend must support; this activity does not build them.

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
  balance and leaves unstated details unchanged. A pronoun-only correction
  cannot change the draft.
- Demonstrate a partial proposal with specific missing or unclear details,
  completion of those details, and saving blocked while required issues remain.
  Paid equal to zero cannot be saved.
- Demonstrate saving blocked for a name matching an already saved customer;
  no existing customer is updated.
- Demonstrate that recording or correcting speech never confirms a record.
  The explicit confirmation action saves the current reviewed details, and
  a failed save does not report success.
- Close and reopen the application flow and demonstrate that an unfinished
  entry, its recording, and its corrections remain available. Verify durable
  retrieval through the backend, including after a backend restart.
- Record what was exercised, what passed, and any verification limits. Backend
  verification does not claim that a browser form or green button was built.

## Open questions

The System Analyst should resolve these with Ibrahim before requirements are
treated as ready for implementation:

- Which rules establish a matching customer name, including Arabic spelling
  variations and spacing? What happens when two unfinished entries use the
  same name?
- How does a spoken correction handle an omitted or non-matching name, and how
  can a user correct the customer's own name while explicitly identifying them?
- Beyond the required fields, Paid greater than zero, Egyptian pounds, and the
  calculated balance, which financial rules apply? Confirm limits for Total,
  overpayment, fractional pounds, and a spoken remaining amount that conflicts
  with Total minus Paid. The notebook proposals do not settle these for speech.
- What access rules apply to speech drafts, recordings, and saved customer
  records? Notebook Import's shared access without sign-in was scoped to that
  feature and is not automatically a speech decision.
- After confirmation, which source recordings and correction history must
  remain available? The interview established unfinished-entry retention.
- What should the user experience when a recording cannot be understood or
  speech processing fails entirely, and how should they retry?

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
| Speech intent and product definition | Capture the interview as a backend handover and add traceable speech product needs. | none; the audio fixtures are already merged | Confirm scope, human confirmation, draft persistence, field-preserving corrections, duplicate-name blocking, and explicit unresolved decisions. |

This documentation changeset contains only this `intent.md` and the update to
`docs/product_definition.md`. It introduces no application code, system
requirements, design artifacts, or test code. Later implementation slices and
their dependencies must be planned before implementation begins.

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
