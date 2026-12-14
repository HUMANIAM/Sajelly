## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="../../../assets/zorba.svg" width="28" height="28" alt="🧭"> **Zorba:** [Imhotep](../../../roles/realization.md), following the [experiment guide](../../../guides/experiment.md)  
⚙️ **Assistant:** [Claude](https://claude.ai/)

## 🎯 Why

See on a real device how Sajelly's account card and Zorba's handover look and behave in native Telegram chat, with code shaped to become the library.

**Intent:** [Approved intent](intent.md)  
**Task:** [TASK-034](../../../../planning/tasks/TASK-034-telegram-feasibility.md)

## 📦 What

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| ▶️ Run | **🤖 AI assistant**<br>How to run each step, and the probe's structure and known gaps.<br>🟡 [experiments/README.md](experiments/README.md) |
| 📡 Bot API transport | **🤖 AI assistant**<br>HTTPS calls within a deadline. Failures sorted as TG-003 describes: rejected, timed out, unknown acceptance, unusable reply. No blind resend; the token never appears in errors or logs.<br>🟢 [telegram_api.py](experiments/telegram_api.py) |
| 🔌 Client boundary | **🤖 AI assistant**<br>Send, receive each update once, replace, acknowledge, fetch voice. Clients write neutral messages; only this file knows Telegram's rich message format.<br>🟢 [channel.py](experiments/channel.py) |
| 🧾 Scripted clients | **🤖 AI assistant**<br>Sajelly's account review (play, correct, confirm, cancel) and Zorba's handover (approve, request changes), with the static examples. They know only the boundary.<br>🟢 [sajelly.py](experiments/sajelly.py)<br>🟢 [zorba.py](experiments/zorba.py) |
| 🧪 Probe | **🤖 AI assistant**<br>One command per experiment step. Authorizes only your private chat, offers a dry run and records sanitized evidence.<br>🟢 [probe.py](experiments/probe.py)<br>🟢 [pyproject.toml](experiments/pyproject.toml)<br>🟢 [.gitignore](experiments/.gitignore) |
| 📋 Plan | **📁 Project**<br>Link the probe PR.<br>🟡 [TASK-034](../../../../planning/tasks/TASK-034-telegram-feasibility.md)<br>🟡 [EPIC-003](../../../../planning/epics/EPIC-003-telegram-bot/README.md) |

**Depends on:** none.

## ❓ Open questions

Auto mode: these are provisional decisions. Is this what you want?

| Question | Ask whom? | Answer |
|---|---|---|
| The intent says "without building production software"; you asked for code that becomes production quickly. Is a library-shaped probe right (standard library, experiment folder, no test suite), promoted later through design and tests? | Ibrahim | Yes (Ibrahim, 2026-12-14): we care about end-to-end verification. |
| Rich message input block names and required table cell fields are not confirmed word for word. Does the first live run accept the card? | Ibrahim, on the first `card` run | Unknown until run. A rejection names the field; `--dry-run` shows the payload. |
| No prerecorded synthetic summary exists; the voice fixtures are WebM customer notes. May the summary be the voice note you record in the `voice` step? | Ibrahim | Yes (Ibrahim, 2026-12-14): the experiment demonstrates Telegram, so it depends on no model provider such as OpenAI. |
| Should the library itself refuse chats that are not authorized, or leave that to each client? | Hemiunu | Provisional: the probe decides; library rule open. |
| The probe is synchronous. Threads or asyncio for TG-003's independent client work? | Hemiunu | Open; decide in the design. |
| Draft PRs #181 and #182 predate the approved planning and add a daemon and durable history. Close them as superseded? | Ibrahim | Recommendation: close. |

## ✅ Definition of Done

- [x] [Contribution guide](../../../contribution/README.md) followed.
- [ ] Applicable [quality gates](../../../guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [ ] A local probe exchanges real text and voice messages with an authorized private Telegram chat.
- [ ] The Sajelly and Zorba scripted interactions are demonstrated with static data and real button callbacks.
- [ ] Observations, screenshots, reusable payloads and limitations are recorded; decisions for the library are linked from the experiment.
- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.

## 🚦 Quality gates

No CI job runs the experiment's code. Ruff and mypy are configured but not run: this machine has no Python. The live run on the contributor's machine is the verification.

<details>
<summary>🔴 Failed (0)</summary>

None observed.

</details>

<details>
<summary>⚪ Pending (3)</summary>

- Live run of all six steps with the lab bot.
- `ruff check`, `ruff format --check` and `mypy` in the experiment folder.
- Sajelly CI on the published revision.

</details>

<details>
<summary>🔵 Running (0)</summary>

None observed.

</details>

<details>
<summary>🟢 Passed (0)</summary>

None claimed.

</details>

## 🔗 Review

[PR #190](https://github.com/HUMANIAM/WebAcademy/pull/190).

Sign-off: [Claude](https://claude.ai/) (Zorba, Imhotep)
