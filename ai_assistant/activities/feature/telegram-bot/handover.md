## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="../../../assets/zorba.svg" width="28" height="28" alt="🧭"> **Zorba:** [Ahmes](../../../roles/analysis.md)  
⚙️ **Assistant:** [ChatGPT](https://chatgpt.com/)

## 🎯 Why

Enable users to communicate with Sajelly through Telegram.

**Intent:** [Approved intent](intent.md)  
**Task:** [TASK-032](../../../../planning/tasks/TASK-032-telegram-communication.md)

## 📦 What

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| 🌱 Intent | **🤖 AI assistant**<br>Approved user intent for Telegram communication with Sajelly.<br>🟢 [intent.md](intent.md) |
| 📋 Plan | **📁 Project**<br>Include the feasibility experiment and its dependency; use one design document.<br>🟢 [EPIC-003/README.md](../../../../planning/epics/EPIC-003-telegram-bot/README.md)<br>🟢 [TASK-032-telegram-communication.md](../../../../planning/tasks/TASK-032-telegram-communication.md)<br>🟡 [TASK-034-telegram-feasibility.md](../../../../planning/tasks/TASK-034-telegram-feasibility.md) |
| 🎯 Product | **🤖 AI assistant**<br>Approved component README: text, audio, buttons and non-blocking communication.<br>🟢 [telegram_bot/README.md](../../../tools/telegram_bot/README.md)<br>🟢 [product.md](product.md) |
| 📐 System requirements | **🤖 AI assistant**<br>Send, receive and recover; short requirements with separate Given / When / Then lines. Final confirmation follows experimentation.<br>🟢 [telegram_bot/docs/requirements.md](../../../tools/telegram_bot/docs/requirements.md) |

**Depends on:** [TASK-034: Telegram feasibility experiment](../../../../planning/tasks/TASK-034-telegram-feasibility.md). [PR #185](https://github.com/HUMANIAM/WebAcademy/pull/185) merged the plan; execution remains in progress.

## ❓ Open questions

| Question | Ask whom? | Answer |
|---|---|---|
| Rich messages: send a client-composed card with text, product icons, a table and action buttons. Preserve layout and actions within Telegram's supported formatting. Confirm rendering and whether editing the same card is needed in TASK-034. | Product Engineer | |
| TG-003: If Telegram may have accepted a send but the response is lost, is reporting uncertain delivery without resending correct? Proposed to avoid duplicates; retry safe failures within the timeout. | Product Engineer | |
| TG-002: Is normal-session duplicate prevention sufficient, without durable delivery guarantees across restarts? Proposed to keep persistence outside the library; Telegram retains updates for at most 24 hours. | Product Engineer | |
| TG-002: Acknowledge clicks to Telegram without application feedback? Proposed yes. If acknowledgement fails, preserve the click and report the failure without repeating the action. | Product Engineer | |
| TG-002: If audio is permanently unavailable, report the failed event and allow later events to arrive. Confirm how to handle the failed event without silently losing it. | Product Engineer | |

## ✅ Definition of Done

- [ ] [Contribution guide](../../../contribution/README.md) followed.
- [ ] Applicable [quality gates](../../../guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [x] Product definition agreed; the library is independent of its clients.
- [ ] System requirements and acceptance conditions agreed; cover the agreed capabilities without client-specific behavior.
- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.

## 🚦 Quality gates

[CI run 710](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589) failed on `aa578ac7cefd1d90431ef7c3f27f93ce24df0a4e`. Cause unverified; see current gates in the PR. No live Telegram verification claimed.

<details>
<summary>🔴 Failed (5)</summary>

- [Tests](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589/job/150960196938)
- [Dependency security](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589/job/150960197133)
- [Static analysis](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589/job/150960197147)
- [Code security](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589/job/150960197183)
- [Lint and format](https://github.com/HUMANIAM/WebAcademy/actions/runs/49076040589/job/150960197225)

</details>

<details>
<summary>⚪ Pending (0)</summary>

None.

</details>

<details>
<summary>🔵 Running (0)</summary>

None.

</details>

<details>
<summary>🟢 Passed (0)</summary>

None.

</details>

## 🔗 Review

[PR #183](https://github.com/HUMANIAM/WebAcademy/pull/183). [Self-review](https://github.com/HUMANIAM/WebAcademy/pull/183#issuecomment-7667505376) · [Review tracker](https://github.com/HUMANIAM/WebAcademy/pull/183#issuecomment-7666944283).

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, Ahmes)
