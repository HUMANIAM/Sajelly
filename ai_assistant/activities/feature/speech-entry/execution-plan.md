# Speech Entry — delivery and verification plan

Status: planned work only; no implementation or test code is authorized by the
current request. [Design entry point](design.md) · [Decision gates](analysis.md#decisions-for-ibrahims-review).

## Review order and phase exits

| Phase | Artifacts for review | Exit condition |
| --- | --- | --- |
| System analysis | [Analysis](analysis.md), [requirements](../../../../docs/system_requirements.md#22-speech-entry-sp) | Ibrahim approves behavior and resolves the listed product policies |
| Low-level design | [Design and class/sequence views](design.md) | Architecture changes and detailed contracts approved; another engineer inspects actual diagrams and source |
| Planning | This plan and [artifact evidence](verification.md) | Implementation slices, dependencies, verification scope, and remaining prerequisites accepted |
| Implementation | Future slice PRs below | Separate authorization; affected design gates closed; relevant runtime evidence recorded |
| System acceptance | Real recordings and complete backend journey | Actual evidence meets the requirements; simulated providers are disclosed |

The current documentation PR is one proposal for review on `voice_entry_feature`,
the shared branch used for this activity. The branch has a legacy name without a
numeric task ID; retain its established `Task: voice_entry_feature` footer and
link [the activity](intent.md), rather than inventing a task identifier.
The preceding intent/UI PRs are merged; this proposal has `Depends On: none`.

## Intended implementation PR slices

All rows are planned, unpublished. Each delivers a narrow backend outcome;
no frontend work is implied. Use real PR numbers and `Depends On:` when published.
Do not start the next slice until its direct parent and prerequisites are clear.

| Slice name | Vertical outcome | Dependency | Reviewer focus and prerequisite |
| --- | --- | --- | --- |
| I1 — durable customer drafts | Accept initial audio into a durable pending draft, discover/resume it, retrieve authorized evidence after restart | none, after design approval | D1/D3/D6/D7; access, decimal serialization, durable metadata/blob lifecycle, packaging and database choice; speech processing remains visibly unavailable until I2 |
| I2 — audio to reviewable proposal | Submit stored audio, run real adapters, poll partial or complete proposal, recover failed attempts | I1 | D5 and provider selection; uncertainty, formats/limits, leases, no transaction across provider calls |
| I3 — typed and named voice correction | Correct an existing draft while preserving unstated fields and durable attempt history | I2 | D2/D4; missing versus empty values, target validation, stale completions, replay lookup before revision check |
| I4 — explicit confirmed customer | Confirm current reviewed version exactly once and reject matching saved names | I3 | D1/D2/D3/D6 resolved; atomic draft/customer transaction, unique constraints, retries, actual commit success |

Dependency order: I1 → I2 → I3 → I4. Target each direct parent's branch while
unmerged so its diff contains only its outcome. No implementation PR exists yet.
Each slice requires separately authorized verification work; this plan does not
authorize adding tests under the repository's explicit test-code restriction.

## Verification matrix

All checks below are **planned**, not passed. Future evidence must record the
requirement link, checked commit, environment, exact steps, result, and limits.

| Requirement | Design owner | Focused unit/component checks | Integration/system evidence |
| --- | --- | --- | --- |
| [SP-001](../../../../docs/system_requirements.md#sp-001--submit-one-new-customer-recording) | SpeechGateway, SpeechEntryService | One-customer parsing; all products preserved; multiple-customer issue | I2: all four WebM inputs through real STT and interpretation; compare every field, disclose model/version and failures |
| [SP-002](../../../../docs/system_requirements.md#sp-002--return-structured-details-and-explicit-issues) | CustomerFields, LedgerService | Exact decimal balance; missing/unclear values; paid <= 0; approved D3 boundaries | I1/I2/I4: serialize partial fields/issues, complete them, attempt confirmation before and after resolution |
| [SP-003](../../../../docs/system_requirements.md#sp-003--apply-only-explicit-corrections) | SpeechEntryService, DraftStore | Omitted/null/empty; unknown fields; named target; name replacement under D4 | I3: paid 3000 → 4000 yields 11000 remaining; pronoun/wrong-name correction leaves fields unchanged; concurrent corrections and late provider completion |
| [SP-004](../../../../docs/system_requirements.md#sp-004--confirm-the-reviewed-version-explicitly) | LedgerService, LedgerStore | No voice save path; state/revision validation; unchanged and retry outcomes | I4: current save; stale review conflict; confirmation during pending correction; lost-response retry produces one customer |
| [SP-005](../../../../docs/system_requirements.md#sp-005--block-matching-saved-names) | LedgerService, database constraints | Approved normalization and workspace scope use identical policy | I4: two transactions confirm same matching name; at most one succeeds; existing record remains unchanged |
| [SP-006](../../../../docs/system_requirements.md#sp-006--resume-durable-unfinished-work) | DraftStore, recording storage | Evidence ordering, scoped retrieval, pending-operation recovery | I1–I3: restart process and discover/resume original draft, audio bytes and corrections; expired/late attempt cannot overwrite |
| [SP-007](../../../../docs/system_requirements.md#sp-007--expose-failures-without-false-success) | All service/store boundaries | Typed failures, invalid output, timeout, no fabricated values | I2/I4: provider failure preserves acknowledged fields; database failure rolls back all writes; uncertain commit resolved by same-version retry |

The final backend journey is upload → review snapshot → typed/voice correction →
restart and resume → explicit confirmation → retry. Use actual storage and the
agreed access mechanism. Show both successful and blocked cases. API evidence
does not establish browser/Android usability or that the green button was built.

## Publication handover

- **PR summary:** Proposed speech system requirements, analysis, low-level class
  and sequence contracts, and gated implementation/verification slices.
- **Design rationale:** Reuse one backend's adapter/store/ledger responsibilities;
  keep model evidence separate from current draft truth and confirmed money.
- **Depends On:** none for this documentation proposal.
- **Reviewer focus:** Decide D1–D7, compare mutation inputs with persisted state,
  inspect exported diagrams at normal width, and challenge restart/race/retry paths.
- **Changed-file notes:** Requirements define observable behavior; analysis records
  gaps and decisions; design and adjacent sources/images define responsibilities
  and interactions; this plan defines delivery/evidence; verification records
  the actual author checks. The PR file comments carry each file's responsibility.
- **Review status:** Author self-review only until another engineer reviews the
  proposal and images. Publication requests that review and does not approve
  requirements, close product decisions, or authorize implementation.

Commit intention: one coherent documentation proposal containing
`docs/system_requirements.md`, this activity's `analysis.md`, `design.md`,
`execution-plan.md`, `verification.md`, and five diagram source/image pairs.
Message: `doc(speech-entry): propose requirements and detailed backend design`,
with `Task: voice_entry_feature`. No unrelated files belong in the commit.
