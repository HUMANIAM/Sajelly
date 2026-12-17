# TASK-029 — Clean Up Old PRs

[Intent](../intent.md)

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-11 |
| 🚦 Status | ⚪ Planned |
| 🎯 Epic | [EPIC-002 — Interaction Layer](../README.md) |
| 🔗 Depends on | None to close the PRs; the tasks below before deleting their branches |
| 📦 PR | No PR needed: closing PRs and deleting branches happen on GitHub |

## 🎯 Outcome

Only live work stays open. This epic replaces the old backend PRs below. Close them now; a closed PR stays readable. Keep a branch until the tasks that learn from it are done, then delete it.

## 🧹 Old PRs

| PR | What it holds | Learn from it in | Close | Delete branch |
|---|---|---|---|---|
| [#127](https://github.com/HUMANIAM/WebAcademy/pull/127) | Contracts for the rest of the backend: session, store, sale model, service, routes, configuration | TASK-023, TASK-026, TASK-027, TASK-028 | Now | After TASK-028 |
| [#115](https://github.com/HUMANIAM/WebAcademy/pull/115) | RED tests: session, service, OpenAI adapter, system | TASK-024, TASK-026, TASK-027, TASK-028 | Now | After TASK-028 |
| [#62](https://github.com/HUMANIAM/WebAcademy/pull/62) | VOICE-003 test cases, written only | TASK-024 | Now | After TASK-024 |
| [#57](https://github.com/HUMANIAM/WebAcademy/pull/57) | First structure: the old `voice_entry` code and adapters, replaced by `speech_entry` on main | Nothing left | Now | Now |
| [#70](https://github.com/HUMANIAM/WebAcademy/pull/70) | First-slice scenarios file; it never reached main | Nothing left | Now | Now |
| [#68](https://github.com/HUMANIAM/WebAcademy/pull/68) | November planning and guides, rewritten since | Nothing left | Now | Now, after #70's |

ℹ️ TASK-024 finds the earlier stub audio model in #135's history, commit `e444508`.

⚠️ Some PRs are built on another's branch: #70 on #68, and #115 on #127. Close the PR on top first. Deleting a branch closes every open PR built on it.

## ✅ Definition of Done

- [ ] #57, #62, #68, #70, #115 and #127 closed, each with a short comment naming the task that learns from it.
- [ ] Branches of #57, #68 and #70 deleted.
- [ ] Branch of #62 deleted after TASK-024.
- [ ] Branches of #115 and #127 deleted after TASK-028.
