# Notebook Import — system impact

## Baseline and source authority

The [epic](../../../product-backlog/epics/EPIC-001-notebook-import/README.md)
links the product, requirements, architecture and workflow reference. They exist
in parent [PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10), commit
`8c232cea9fdb5978073740f03664ba0ec2771624`. This planning PR is stacked on that
import, without modifying those baselines or claiming they implement anything.

Sajelly currently has no application, database schema, ledger, authentication,
test suite, or CI gate. Its Python metadata still describes `zorba-tools` and
names missing source modules. The imported Zorba roles/templates and other epic
links are absent. Use available WEB Academy conventions rather than inventing
missing workflow files. These gaps do not prevent a reviewable plan, but block
real implementation acceptance until prerequisite owners deliver approved work.

## Responsibilities and future impact

| Area | Intended responsibility | Phase 1 impact |
| --- | --- | --- |
| Client | Camera submission, separate source/candidate review, honest result display | Feature criteria only |
| API | Authorized upload, review and confirmation boundaries; thin HTTP layer | No endpoints or DTOs fixed |
| Photo Import Handler | Image/candidate lifecycle, individual review, ledger handoff | Scope and state risks recorded |
| Image Adapter | External extraction into untrusted candidate information | Provider/contract selection deferred |
| Persistence | Original image and review/provenance state; survive restart | No table design or migration |
| Ledger Service/Store | Financial validation, confirmation authorization, durable history | External DEP-003, no new ledger implementation |
| Verification | Requirement-labelled tests, real persistence and Android E2E evidence | Scenario plan only; no test claims |

## Concrete reuse candidates

The WEB Academy project is a pattern/reference source, not a runtime dependency.
Phase 2 must record whether each pattern fits before adapting it into Sajelly.

- [Upload policy and validation](../../../../backend/src/features/attachments/validation.py):
  bounded file validation; notebook-specific types/limits must be agreed, not
  inherited blindly from cover images.
- [AttachmentCommitGuard](../../../../backend/src/features/attachments/commit_guard.py):
  compensate uploaded files when a database commit fails; inspect lifecycle
  before applying it to original notebook evidence.
- [SQL helpers](../../../../backend/src/features/shared/repo/sql_helpers.py):
  explicit commit ownership and consistent persistence error handling.
- [Attachment verification](../../../../backend/src/tests/features/attachments/test_validation.py)
  and [shared fixtures](../../../../backend/src/tests/features/attachments/conftest.py):
  reusable test organization; new tests must use Given/When/Then comments and
  identify the requirements they verify.
- [Frontend feature layering](../../../../frontend/src/features/skill/api.ts):
  transport → repository → service → hooks → UI separation; evaluate suitability
  after choosing Sajelly's client setup, without importing WEBAcademy product behavior.
- [Feature-pack templates](../../../../backend/ai_assistant/templates/feature-pack/definition.md)
  and [feature-lead charter](../../../../backend/ai_assistant/skills/webacademy-feature-lead/SKILL.md):
  planning anchor, contract, impact, execution, later owner briefs and evidence.

## Risk review

| Risk | State that must decide behavior | Verification obligation |
| --- | --- | --- |
| OCR confidence treated as authorization | Stored individual reviewer decision and approved confirmation evidence | Unreviewed/uncertain candidates never mutate ledger |
| Stale UI or corrected candidate uses old approval | Current stored candidate and exact confirmed details | Reject stale/replayed/conflicting mutations |
| Similar customer names silently merged | Explicit resolved customer identity validated by Ledger Service | Ambiguity and separate-record scenarios |
| Timeout after actual commit causes duplicate | Durable ledger/provenance outcome | Lost-response retry and concurrent confirmation evidence |
| Database failure leaves source/provenance inconsistent | Coordinated persistent state, not optimistic UI success | Failure, restart, source retrieval and cleanup checks |
| Private images bypass role controls | Real authorized identity and responsibility | API and image access negative scenarios |
| Narrow happy path hides empty/partial extraction | Original page plus complete stored candidate set | Zero/partial/missed-entry comparison |

No regressions can be proven by runtime tests in this planning PR. The
[traceability matrix](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md)
requires those tests in implementation PRs. This is a concise rationale for
document consistency checks now; it is not an exception to future regression evidence.

Debt decision: expose inherited missing-runtime/scaffold/documentation gaps as
`DEP-001`–`DEP-003` and decision gates; do not repair unrelated import material.
Retro decision: no separate daily retro is needed for this planning-only slice;
the review report records findings and resolutions for the feature handoff.
