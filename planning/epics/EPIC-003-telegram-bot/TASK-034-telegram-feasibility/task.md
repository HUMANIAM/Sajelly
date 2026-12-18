# TASK-034: Verify Telegram communication feasibility

[Intent](intent.md) · [Handover](handover.md) · [Experiment](experiments/README.md)

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-13 |
| 🚦 Status | 🟡 In progress |
| 🎯 Epic | [EPIC-003](../README.md) |
| 📚 Inputs | [Intent](intent.md) · [Experiment guide](experiments/README.md) |
| 🔗 Depends on | None |
| 📦 PR | [#185](https://github.com/HUMANIAM/Sajelly/commit/f848709787451a1952e0870899d030261c96f90a) (plan) · [#190](https://github.com/HUMANIAM/Sajelly/commit/678cae5fe53503d89a6a6e5ab1c57370e8dd2568) (probe) |

## 🎯 Outcome

Verify that native Telegram chat can carry the interactive experience needed by Sajelly and Zorba, using direct Bot API calls and predefined data. Keep the experiment isolated from production, with reusable communication examples and evidence.

## 📋 Plan

1. Connect a dedicated test bot to a private chat.
2. Send and receive plain text and voice, then send a structured account card with actions.
3. Exercise Sajelly's review loop and a Zorba handover using the same probe.
4. Record what works, what fails and what the production library needs.

Follow the [experiment guide](experiments/README.md). No agents, model calls, ledger, Mini App, production library or unit-test suite in this task. Real Telegram communication is the verification.

## ✅ Definition of Done

- [x] [Contribution guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [ ] A local probe exchanges real text and voice messages with an authorized private Telegram chat.
- [ ] The Sajelly and Zorba scripted interactions are demonstrated with static data and real button callbacks.
- [ ] Observations, screenshots, reusable payloads and limitations are recorded; decisions for the library are linked from the experiment.
- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
