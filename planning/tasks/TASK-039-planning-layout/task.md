# TASK-039: Plan the Sajelly folder refactor

| | |
|---|---|
| 👤 Contributor | [Ibrahim](https://github.com/HUMANIAM) |
| 📅 Created | 2026-12-14 |
| 🚦 Status | 🔎 In review |
| 🎯 Epic | None |
| 📚 Inputs | [Intent](intent.md) · [Current layout](../../../../ZORBA.md#-project-registration) |
| 🔗 Depends on | None |
| 📦 PR | [#199](https://github.com/HUMANIAM/WebAcademy/pull/199) · [Handover](handover.md) |

## 🎯 Outcome

Give contributors a reviewable plan for organizing Sajelly’s work. This first PR moves no files.

## 📋 Plan

Review one PR at a time. Ibrahim merges each before the next starts.

| Step | What to review |
|---|---|
| 1. Entry point | `planning/README.md` explains the layout and links to templates and epics. |
| 2. Templates | Keep `intent.md`, `epic.md`, `task.md`, `verification_report.md`, `handover.md` and `review.md` directly in `templates/`. Add `role.md` for existing review requests such as `product.md`. Explain each in the templates README. |
| 3. Epics | `epics/README.md` indexes the epics. Each epic README defines the outcome and links to its tasks. |
| 4. Records | Start with Telegram Bot. Migrate one epic at a time, splitting larger ones by task. Check links in both directions. |

Each task lives at `planning/epics/EPIC-xxx-name/TASK-xxx-name/`. Keep the activity name in task metadata. Keep its intent, evidence, role messages, handover and review together. Link shared records.

Separate moves from link repairs in distinct commits. Compare file hashes before fixing links, then verify the targets. Account for every original file. Keep unmatched records in place until we agree where they belong.

After all replacement PRs merge, check both old branches for unique work. Close [#196](https://github.com/HUMANIAM/WebAcademy/pull/196) before [#195](https://github.com/HUMANIAM/WebAcademy/pull/195), then delete their branches.

## ✅ Definition of Done

- [x] [Contribution guide](../../../../README.md#contribution-expectations) followed.
- [ ] Applicable [quality gates](../../../../README.md#quality-gates) passed.
- [x] Handover clear and reviewable.
- [ ] Intent and task agreed.
- [x] This PR adds only the intent, task and handover.
- [x] The plan separates folder moves, link repairs and documentation.
- [x] The plan accounts for existing records and defers branch cleanup.
- [x] Expected outcome delivered and verified.
- [x] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
