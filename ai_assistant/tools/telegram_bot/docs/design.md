# 📐 Telegram communication design

[Architecture](architecture.md) · [Requirements](requirements.md)

## Library contract

```plantuml
@startuml
class TelegramBot {
  +register(name: str, handler: MessageHandler, default: bool = false)
  +run()
  +send(sender: str, text: str)
}
class Message {
  +sender: str
  +text: str
}
interface MessageHandler {
  +handle(message: Message, history: list[Message])
}
TelegramBot --> MessageHandler : registered callbacks
MessageHandler ..> Message
@enduml
```

- Register unique single-word names, case-insensitively, with exactly one default before polling. The handler and send/run operations are async.
- Authorized original text is recorded before routing. Each callback receives the chronological snapshot through its message. A callback cannot mutate stored history.
- A leading single-word name and comma is an explicit address. Unknown names receive feedback. A multiword phrase containing commas is ordinary text.
- Poll the Bot API with an update offset. Store accepted update IDs and the latest offset with history in SQLite transactions. Ignore unauthorized updates without storing their text.
- Send only as a registered participant; prefix the sender and split long plain-text replies within Telegram's limit. Record successfully delivered chunks. A failed delivery raises a sanitized error. Transport failures are logged without tokens or message bodies; polling failure retries after a delay.
- Callback execution does not block reception or sending. On shutdown cancel and await callbacks; close owned history. A callback failure is logged and does not kill polling.

## Daemon contract

```plantuml
@startuml
actor Contributor
participant TelegramBot
participant Zorba
participant Codex
Contributor -> TelegramBot : Implementer, review this
TelegramBot -> Zorba : callback(message, history)
Zorba -> Codex : exec(role, context)
Codex --> Zorba : agent message event
Zorba -> TelegramBot : send(Implementer, text)
TelegramBot --> Contributor : message
Contributor -> TelegramBot : implementer status
TelegramBot -> Zorba : default callback
Zorba -> TelegramBot : send(Implementer, running)
Codex --> Zorba : completion
@enduml
```

A single daemon owns the active role and task. Reserve the active slot before awaiting work. Reject other work as busy; exact start/stop/status remain available. Stop only the matching role, cancel the task and terminate its process group, preserving files. Never report stopped until cancellation finishes. Clear active state on success, failure and cancellation. A start launches from the project root and history, not a resumed conversation.

Codex runs with `codex exec --json --sandbox workspace-write -`, prompt via stdin, no shell. Forward completed agent-message items, including intermediate messages, in order. A successful turn requires a final user-facing message and successful process exit; report a failed turn or unusable output as a role-specific failure. No raw tool output, stderr, credentials or internal reasoning is forwarded. Close subprocess on cancellation, including children within its process group.

The operator supplies project directory, bot token, authorized chat/user IDs and private history location. Reject invalid configuration before starting. Roles come from the registered project engineering entry point; the first MVP uses the existing role files in Sajelly. The daemon does not perform engineering itself.

## Physical structure

| File | Responsibility |
|---|---|
| `telegram_bot.py` | Library and Bot API transport |
| `../zorba.py` | Daemon, role dispatch and Codex adapter |
| `../test/` | Requirement-linked component and integration tests |

Provider connection and diagram rendering are separate verification obligations. No real deployment is authorized.
