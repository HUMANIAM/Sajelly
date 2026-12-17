# Decouple Zorba and Sajelly guidance

**Contributor:** [Ibrahim](https://github.com/HUMANIAM) · **Assistant:** Codex · **Review:** [Approved by Ibrahim on 2026-12-14](review.md)

## 🎯 Outcome

Use [ZORBA.md](../../../../ZORBA.md) as the sole bridge between reusable engineering guidance and Sajelly’s project rules. [Intent](intent.md) · [PR #192](https://github.com/HUMANIAM/Sajelly/commit/d1de5b25f2805d0954a1c9bbfe573b4db0ab9f76)

## 📋 Work package

Review and merge in order. Each dependent draft targets its predecessor.

| PR | Outcome | Depends on | Reviewer focus |
|---|---|---|---|
| 1. [#192](https://github.com/HUMANIAM/Sajelly/commit/d1de5b25f2805d0954a1c9bbfe573b4db0ab9f76) | Separate the guidance in both directions. | None | Can each side stand alone? |
| 2. Planning contract #195 | Add the planning index, one intent template, an epic README and task templates for the task, optional verification report, handover and review. | #192 merged | Do folders mirror the templates? Does the review tracker group lessons across PRs with evidence? |
| 3. Migration #196 | Move existing records into planning and update links. | Planning contract merged | Preserve history, including incomplete records and tasks without epics. |

## ✅ Definition of Done

- [x] [Contribution guide](../../../contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/Sajelly/blob/27cab5f0ab284b5d3c820e5973817b6563ce18b7/ai_assistant/guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [x] Reusable Zorba guidance resolves without the Sajelly project tree.
- [x] Sajelly's current guidance and task template use project knowledge or the registration bridge.
- [x] Project layouts and templates are registered choices; Zorba formats remain optional defaults.
- [x] Existing activity records stay in place; planning templates and migration remain later work.
- [x] Expected outcome delivered and verified.
- [x] Self-review completed.
- [x] Review findings resolved.
- [x] Contribution accepted.
