# 🏛️ Telegram communication architecture

[Product](../README.md) · [Requirements](requirements.md)

```mermaid
flowchart LR
    H["👤 Contributor"] <-->|Text| T["Telegram"]
    T <-->|Bot API| B["TelegramBot library"]
    B --- S["Private SQLite history"]
    B <-->|Callbacks and send| Z["Zorba daemon"]
    Z <-->|One execution| C["Codex CLI"]
    C --- P["Selected project"]
```

| Responsibility | Owner |
|---|---|
| Receive, authorize, route, send and preserve history | Telegram library |
| Role registration, context, actions, busy state, execution errors | Zorba daemon |
| Engineering reasoning and project changes | Coding agent |

One Python process. No queue, broker, backend service or general agent framework. The daemon uses the library as a client. Neither the library nor its history knows about engineering roles.

Use the Python standard library: HTTPS JSON requests to the documented [Telegram Bot API](https://core.telegram.org/bots/api), SQLite for durable history and update deduplication, and asyncio for overlapping communication and process execution. A bounded transport call runs off the event loop. The documented [Codex noninteractive JSON interface](https://developers.openai.com/blog/eval-skills) provides user-facing agent messages; no shell invocation or terminal scraping.

## Decisions for the experiment

- Linux/POSIX runtime, Python 3.11+, one private chat, one registered user and one process per history file. No new runtime dependency.
- Keep token and history outside the project. Strip Telegram settings from child process environment. Never pass the token to Codex or log request URLs.
- Record accepted updates before dispatch. A crash between acceptance and dispatch can lose work; history is not a recovery queue. Acknowledgment is not proof of completed work.
- Use Codex workspace-write sandbox and no interactive approvals. Project scope is expressed in the prompt; external service access and sandbox behavior require live verification. Do not automatically publish or merge.
- Local tests exercise the boundaries with controlled substitutes. Live Telegram and Codex require authorized credentials and an installed CLI.

The above decisions are delegated engineering assumptions, not independent approval.
