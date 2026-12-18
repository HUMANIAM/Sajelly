# ✅ Telegram communication verification

[Requirements](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/docs/requirements.md) · [Design](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/docs/design.md) · [TASK-032](task.md)

Test design uses authorized synthetic messages, temporary history and controlled transport/agent substitutes. No production credentials. Test the public library and daemon behavior together where useful; use a real subprocess with a controlled CLI fixture to verify cancellation and event handling. Live acceptance is separate.

| Test case | Given / When / Then | RED | GREEN |
|---|---|:---:|:---:|
| TC-COM-001-001 | Authorized text update in the private chat; receive it; callback sees original text and contributor identity. | ⚪ | ⚪ |
| TC-COM-002-001 | Registered Implementer; receive `iMpLeMeNtEr, review this`; only its callback receives original text. | ⚪ | ⚪ |
| TC-COM-002-002 | Unknown single-name address `Unknown, review this`; receive it; report unknown participant without invoking work. | ⚪ | ⚪ |
| TC-COM-002-003 | Receive `For tomorrow, review this`; default receives original text. | ⚪ | ⚪ |
| TC-COM-003-001 | Receive `What should we do next?`; default callback receives it. | ⚪ | ⚪ |
| TC-COM-004-001 | Registered sender; send an Architect message; recipient sees sender and exact content. Long text is split within the API limit. | ⚪ | ⚪ |
| TC-COM-004-002 | Transport send fails; caller receives a sanitized failure; unsent content is not recorded. | ⚪ | ⚪ |
| TC-COM-005-001 | Agent emits a final message and completes successfully; contributor receives it once, identified by role. | ⚪ | ⚪ |
| TC-COM-006-001 | Complete one exchange; start a follow-up; previous messages and the new request reach the agent. | ⚪ | ⚪ |
| TC-COM-007-001 | Exchange authorized incoming and delivered outgoing messages; restart; observe ordered history including original text and no replay of accepted update. | ⚪ | ⚪ |
| TC-COM-008-001 | Invoke a role after prior exchanges; agent receives original request, complete history, role file and project root. | ⚪ | ⚪ |
| TC-COM-009-001 | Keep an agent callback running; it emits a question; receive it before completion and remain able to receive another message. | ⚪ | ⚪ |
| TC-COM-010-001 | Keep one role running; send another work request and explicit start; report busy without another invocation. | ⚪ | ⚪ |
| TC-CTL-001-001 | Idle role; explicit start; receive confirmation and start from current project state. Stop and start again; use current history, not session restoration. | ⚪ | ⚪ |
| TC-CTL-002-001 | Running role; stop it; cancellation completes, project changes remain, stop is confirmed and status becomes not running. | ⚪ | ⚪ |
| TC-CTL-002-002 | One role running; stop a different role; report not running and leave the first role active. | ⚪ | ⚪ |
| TC-CTL-003-001 | Request status while active and idle; report the correct state without invoking work. | ⚪ | ⚪ |
| TC-CTL-004-001 | Send `implementer restart` and `unknownrole start`; report unsupported action and unknown role; do not invoke work. | ⚪ | ⚪ |
| TC-SAFE-001-001 | Send from wrong user, wrong chat and non-text update; no callback, no recorded unauthorized text. | ⚪ | ⚪ |
| TC-ERR-001-001 | Agent startup fails; receive role-specific failure, no success, status not running. | ⚪ | ⚪ |
| TC-ERR-001-002 | Agent emits progress then fails; receive role-specific failure and status not running. | ⚪ | ⚪ |
| TC-TELEGRAM-001 | Duplicate registration, no default and duplicate default rejected before polling. | ⚪ | ⚪ |
| TC-CODEX-001 | Controlled CLI child emits JSON progress and final message; observe both, process completes; no raw events or token in child. | ⚪ | ⚪ |
| TC-CODEX-002 | Controlled CLI child blocks after writing a project file; cancel; process ends and file remains. | ⚪ | ⚪ |
| TC-CODEX-003 | Controlled CLI exits nonzero or without a successful final message; report failure. | ⚪ | ⚪ |
| TC-LIVE-001 | Authorized Telegram private chat and installed authenticated Codex; send, receive progress/final, follow up, status, stop and restart; inspect durable history. | ⚪ | ⚪ |

⚪ Not executed · 🔴 Expected assertion failure · 🟢 Pass · ⚠️ Broken/infrastructure

## Evidence

Not executed. Record exact revision, command, environment and results during realization. Live provider and actual diagram rendering must not be inferred from controlled substitutes.
