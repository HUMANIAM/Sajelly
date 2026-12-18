# TASK-040: Give Sajelly its own repository

| | |
|---|---|
| 👤 Contributor | [Ibrahim](https://github.com/HUMANIAM) |
| 📅 Created | 2026-12-17 |
| 🚦 Status | 🔎 In review |
| 🎯 Epic | None |
| 📚 Inputs | [Intent](intent.md) · [Planning layout](../TASK-039-planning-layout/task.md) · [Zorba](https://github.com/HUMANIAM/Zorba) |
| 🔗 Depends on | None |
| 📦 PR | [#2](https://github.com/HUMANIAM/Sajelly/pull/2) · [#3](https://github.com/HUMANIAM/Sajelly/pull/3) · [#4](https://github.com/HUMANIAM/Sajelly/pull/4) · [#5](https://github.com/HUMANIAM/Sajelly/pull/5) · [#6](https://github.com/HUMANIAM/Sajelly/pull/6) · [#8](https://github.com/HUMANIAM/Sajelly/pull/8) · [#9](https://github.com/HUMANIAM/Sajelly/pull/9) · [#10](https://github.com/HUMANIAM/Sajelly/pull/10) · removal PR in the previous repository · [Handover](handover.md) |

## 🎯 Outcome

Sajelly lives in this repository with its whole history, uses Zorba from the [Zorba repository](https://github.com/HUMANIAM/Zorba), keeps its own records in [planning](../../README.md), and refers to nothing outside itself except Zorba.

## 📋 Plan

One small PR at a time; Ibrahim merges each before the next.

| Step | PR |
|---|---|
| 1. Keep the early work on `inception` and empty `main`. | #2 |
| 2. Bring Sajelly’s history over, byte for byte. | #3 |
| 3. Run Sajelly’s checks here. | #4 |
| 4. Remove every reference to the previous repository. | #5, #6 |
| 5. Use Zorba from its own repository. | #8 |
| 6. Repair links that lead nowhere. | #9 |
| 7. Bring Sajelly’s remaining records into planning. | #10 |
| 8. Remove Sajelly from the previous repository. | A PR in that repository |

## ✅ Definition of Done

- [ ] [Contribution guide](../../../README.md#contribution-expectations) followed.
- [x] Applicable [quality gates](../../../README.md#quality-gates) passed.
- [x] Handover clear and reviewable.
- [ ] Intent and task agreed.

- [x] `inception` keeps this repository’s 18 early commits.
- [x] `main` carries Sajelly’s 607 commits, byte-identical to the source at the move.
- [x] `realization/voice-interaction-store` keeps its 21 commits on the same history.
- [x] The backend checks run here and pass.
- [x] No file mentions the previous repository.
- [x] There is no `ai_assistant/`; `ZORBA.md` refers to the Zorba repository.
- [x] No relative link points to a missing file or section, and every GitHub link resolves.
- [x] Sajelly’s own records live in planning.
- [x] `main` accepts changes only through PRs with passing checks.
- [ ] The previous repository no longer holds Sajelly.

- [x] Expected outcome delivered and verified.
- [x] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
