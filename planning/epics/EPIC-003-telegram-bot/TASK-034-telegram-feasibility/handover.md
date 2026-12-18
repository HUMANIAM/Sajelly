## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="28" height="28" alt="🧭"> **Zorba:** [Imhotep](https://github.com/HUMANIAM/Zorba/blob/main/roles/realization.md), following the [experiment guide](https://github.com/HUMANIAM/Zorba/blob/main/guides/experiment.md)  
⚙️ **Assistant:** [Claude](https://claude.ai/)

## 🎯 Why

See on a real device how Sajelly's account card and Zorba's handover look and behave in native Telegram chat, with code shaped to become the library.

**Intent:** [Approved intent](intent.md)  
**Task:** [TASK-034](task.md)

## 📦 What

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| ▶️ Run | **🤖 AI assistant**<br>A guided walk from BotFather to your phone: create the bot, give the key (hidden prompt, environment or flag), let Zorba find you, try Sajelly, share what you felt, fix common errors.<br>🟡 [experiments/README.md](experiments/README.md) |
| 📡 Bot API transport | **🤖 AI assistant**<br>HTTPS calls within a deadline. Failures sorted as TG-003 describes: rejected, timed out, unknown acceptance, unusable reply. No blind resend; the token never appears in errors or logs.<br>🟢 [telegram_api.py](experiments/telegram_api.py) |
| 🔌 Client boundary | **🤖 AI assistant**<br>Send, receive each update once, replace, acknowledge, fetch voice. Clients write neutral messages; only this file knows Telegram's rich message format.<br>🟢 [channel.py](experiments/channel.py) |
| 🧾 Sajelly client | **🤖 AI assistant**<br>Scripted review with the static example, redesigned after the first run for people who cannot read: one wide table with an icon on every line, a draft status, one ✅ confirm button, then the voice note. Any voice or text correction closes the card and sends the corrected one, its change marked ✏️. After ✅ it says the entry was saved and invites the next customer (➕ عميل جديد). Knows only the boundary.<br>🟢 [sajelly.py](experiments/sajelly.py) |
| 📝 Evidence | **🤖 AI assistant**<br>Two live runs on the contributor's device: the card rendered, then the redesigned card with sections and highlights. Decisions recorded in the experiment log.<br>🟢 [2026-12-14-card-first-run.png](experiments/evidence/2026-12-14-card-first-run.png)<br>🟢 [2026-12-14-card-confirmed.png](experiments/evidence/2026-12-14-card-confirmed.png) |
| 🧪 CLI | **🤖 AI assistant**<br>`--entry` and `--telegram_key`. Greets `TELEGRAM_CHAT_ID` at start, or finds you when you press Start. Asks in Telegram for missing recordings. Saves what you send next to the entry and records sanitized evidence.<br>🟢 [telegram_bot_cli.py](experiments/telegram_bot_cli.py)<br>🟢 [pyproject.toml](experiments/pyproject.toml)<br>🟢 [.gitignore](experiments/.gitignore) |
| 📋 Plan | **📁 Project**<br>Link the probe PR.<br>🟡 [TASK-034](task.md)<br>🟡 [EPIC-003](../README.md) |

**Depends on:** none.

## ❓ Open questions

Auto mode: these are provisional decisions. Is this what you want?

| Question | Ask whom? | Answer |
|---|---|---|
| The intent says "without building production software"; you asked for code that becomes production quickly. Is a library-shaped probe right (standard library, experiment folder, no test suite), promoted later through design and tests? | Ibrahim | Yes (Ibrahim, 2026-12-14): we care about end-to-end verification. |
| Rich message input block names and required table cell fields are not confirmed word for word. Does the first live run accept the card? | Ibrahim, on the first run | Yes (2026-12-14): headings, paragraphs, tables, buttons, `colspan` section rows and `marked` highlights. |
| No prerecorded synthetic summary exists; the voice fixtures are WebM customer notes. May the scripted audio be your own synthetic recordings? | Ibrahim | Yes (Ibrahim, 2026-12-14): the experiment demonstrates Telegram, so it depends on no model provider such as OpenAI. |
| The entry folder holds `summary.ogg` and `correction.ogg`, recorded through the bot when missing; what you send is saved in `<entry>/received/`. Right files and place? | Ibrahim | Provisional: yes. |
| Telegram lets a bot write first only after the user pressed Start. Is "press Start once, then set `TELEGRAM_CHAT_ID` and be greeted at every start" the right way for the bot to reach out? | Ibrahim | Provisional: yes. |
| The CLI serves the first private chat that writes to the bot. Should the library itself refuse other chats, or leave that to each client? | Ibrahim, then Hemiunu | Provisional: the CLI decides; library rule open. |
| The product defines [ENTRY-005 Cancel the entry](../../../../docs/product_definition.md#entry-005). The experiment drops cancel: an unconfirmed entry stays a draft (ENTRY-008). Should the product say that not confirming is how a user leaves an entry in Telegram? | Ptahhotep | Open; experiment finding for the product. |
| The card says "saved" after ✅, but it always shows the fixed example, and only the recordings are kept (in `received/`). Should a real user, such as your sister entering real customers, wait for the Speech Model, so her entries are understood and her data is not lost? | Ibrahim | Recommendation: yes. Until then, use synthetic entries only. |
| You asked for one Sajelly CLI. The task plan also lists the Zorba handover (step 5) and failure cases (step 6). Defer both to a follow-up under TASK-034? | Ibrahim | Provisional: deferred; the task stays unchanged until you decide. |
| The CLI is synchronous. Threads or asyncio for TG-003's independent client work? | Hemiunu | Open; decide in the design. |
| Draft PRs #181 and #182 predate the approved planning and add a daemon and durable history. Close them as superseded? | Ibrahim | Recommendation: close. |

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

[PR #190](https://github.com/HUMANIAM/Sajelly/commit/678cae5fe53503d89a6a6e5ab1c57370e8dd2568).

Sign-off: [Claude](https://claude.ai/) (Zorba, Imhotep)
