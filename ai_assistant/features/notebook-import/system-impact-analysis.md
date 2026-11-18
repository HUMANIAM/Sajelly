# Notebook Import — system impact

## Baseline and source authority

The [epic](../../../product-backlog/epics/EPIC-001-notebook-import/README.md)
links the product, requirements, architecture and workflow reference. They exist
in parent [PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10), commit
`8c232cea9fdb5978073740f03664ba0ec2771624`. This planning PR is stacked on that
import, without modifying those baselines or claiming they implement anything.

At the planning baseline, Sajelly had no application, database schema, ledger,
authentication, test suite, or CI gate. The inherited metadata described `zorba-tools` and
named missing modules; imported role/template references were also absent.
This section records that baseline rather than claiming current runtime delivery.
Use [Sajelly’s workflow](../../../AGENTS.md) for current work. Missing local
capabilities remain explicit blockers until prerequisite owners deliver them.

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

## Sajelly implementation guidance

The [design entry point](design.md) owns the current contracts and links to
Sajelly's typed declarations. Those declarations support design review; they
are not working routes, persistence, provider clients, or tests. Implementation
must satisfy these local responsibilities:

- **Upload validation:** bound accepted types and sizes using the agreed notebook-image contract; do not infer unknown limits.
- **Upload compensation:** coordinate original-image storage with durable state and clean up unreferenced uploads after a failed commit, preserving retained evidence.
- **Transactions:** keep commit/rollback ownership explicit, preserve lock order, and expose persistence failures accurately through Sajelly's boundaries.
- **Verification:** use [Sajelly's scenario matrix](design-verification.md) and traceability to identify the requirements each future test proves. Missing test fixtures are work to deliver, not evidence that testing exists.
- **Client layering:** keep UI, hooks, service, repository, and transport responsibilities separate as specified in the [frontend brief](owner-briefs/frontend.md).
- **Engineering handoff:** follow Sajelly's [activity contract](../../roles/engineering_activity.md) and [design review guide](../../guides/design_review_guide.md). Record decisions, dependencies, owner briefs, and actual verification in the feature workspace.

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
