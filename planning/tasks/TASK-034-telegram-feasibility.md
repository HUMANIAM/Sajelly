# TASK-034: Verify Telegram communication feasibility

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-13 |
| 🚦 Status | 🟡 In progress |
| 🎯 Epic | [EPIC-003 (proposed in PR #183)](https://github.com/HUMANIAM/WebAcademy/blob/e8eac8edf206a6196c05d2824274bf584c1af354/Sajelly/planning/epics/EPIC-003-telegram-bot/README.md) |
| 📚 Inputs | [Intent](../../ai_assistant/activities/test/telegram-bot-feasibility/intent.md) · [Experiment guide](../../ai_assistant/activities/test/telegram-bot-feasibility/experiments/README.md) |
| 🔗 Depends on | None |
| 📦 PR | [#185](https://github.com/HUMANIAM/WebAcademy/pull/185) |

## 🎯 Outcome

Verify that native Telegram chat can carry the interactive experience needed by Sajelly and Zorba, using direct Bot API calls and predefined data. Keep the experiment isolated from production, with reusable communication examples and evidence.

## 📋 Plan

1. Connect a dedicated test bot to a private chat.
2. Send and receive plain text and voice, then send a structured account card with actions.
3. Exercise Sajelly's review loop and a Zorba handover using the same probe.
4. Record what works, what fails and what the production library needs.

Follow the [experiment guide](../../ai_assistant/activities/test/telegram-bot-feasibility/experiments/README.md). No agents, model calls, ledger, Mini App, production library or unit-test suite in this task. Real Telegram communication is the verification.

## ✅ Definition of Done

- [x] [Contribution guide](../../ai_assistant/contribution/README.md) followed.
- [ ] Applicable [quality gates](../../ai_assistant/guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [ ] A local probe exchanges real text and voice messages with an authorized private Telegram chat.
- [ ] The Sajelly and Zorba scripted interactions are demonstrated with static data and real button callbacks.
- [ ] Observations, screenshots, reusable payloads and limitations are recorded; decisions for the library are linked from the experiment.
- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
