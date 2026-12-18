# 🎯 EPIC-003: Telegram Bot Library

[Epics](../README.md)

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-13 |
| 🚦 Status | 🟡 In progress |

## 🌍 Product outcome

Provide an independent Telegram Bot library that enables Sajelly and Zorba to communicate with their users. The library handles communication and recovery without blocking unrelated client work.

[Intent](TASK-032-telegram-communication/intent.md) · [Product](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/README.md) · [Requirements](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/docs/requirements.md)

## 🎯 Scope

| ✅ Included | ⏭️ Deferred |
|---|---|
| Text, audio and interactive buttons; rich messages subject to feasibility | Mini Apps and general-purpose file transfers |
| Telegram communication and recovery | Client-specific behavior and integration into individual applications |

## 📋 Tasks

| Task | Outcome | PR | Status |
|---|---|---|---|
| [TASK-034](TASK-034-telegram-feasibility/task.md) | Verify communication feasibility for both clients | [#185](https://github.com/HUMANIAM/Sajelly/commit/f848709787451a1952e0870899d030261c96f90a), [#190](https://github.com/HUMANIAM/Sajelly/commit/678cae5fe53503d89a6a6e5ab1c57370e8dd2568) | 🟡 In progress |
| [TASK-032](TASK-032-telegram-communication/task.md) | Agree on intent, product and system requirements using TASK-034 evidence | [#183](https://github.com/HUMANIAM/Sajelly/commit/b29813f9df2b0d4596a773dcfd6fcd9bd6fe4aa0) | 🟡 In progress; awaiting experiment results |
| Design | Agree on the library interfaces and interactions in one design document | Not yet created | ⚪ Planned |
| Test design | Define verification against the agreed contract | Not yet created | ⚪ Planned |
| Realization and verification | Implement and demonstrate the library against its requirements | Not yet created | ⚪ Planned |

Tasks receive IDs and files when started. Link the design from the library README when available.

## ❓ Open decisions

[Planning handover](TASK-032-telegram-communication/handover.md#-open-questions).

## ✅ Definition of Done

- [ ] Product outcome demonstrated using the independent library.
- [ ] In-scope requirements verified, including communication with the real Telegram service.
- [ ] All required tasks completed.
- [ ] Contributor acceptance.
