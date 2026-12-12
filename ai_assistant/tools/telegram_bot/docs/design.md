# 💬 Telegram Bot: Design

[Tool definition](../README.md) · [Requirements](requirements.md)

A Python library for text communication. It owns Telegram polling, routing
and conversation history. The client owns what happens when a message arrives.

## 📐 Public contract

```mermaid
classDiagram
    direction TB
    class TelegramBot {
        +register(name: str, handler: MessageHandler, default: bool = false)
        +run()
        +send(sender: str, text: str)
    }
    class MessageHandler {
        <<callback>>
        +handle(message: Message, history: list~Message~)
    }
    class Message {
        +sender: str
        +text: str
    }
    TelegramBot --> MessageHandler : registered by name
    MessageHandler ..> Message
```

| Operation | Client contract |
| --- | --- |
| `register` | Register a unique participant name and callback before running. Select exactly one default participant. |
| `run` | Receive messages from the authorized contributor until stopped by the client. |
| `send` | Send text to the configured Telegram chat as a registered participant. Report delivery failure to the caller. |

`run`, `send` and callbacks are asynchronous. Receiving and sending remain
available while a callback is working. Each callback receives the original
message and a chronological history snapshot including that message.
History survives restarts; successfully sent messages are recorded.

## 🔄 Using the tool

```mermaid
sequenceDiagram
    actor H as 👤 Human
    participant T as 💬 Telegram
    participant B as TelegramBot
    participant C as Registered client
    C->>B: register("Designer", handler)
    C->>B: register("Zorba", defaultHandler, default=true)
    C->>B: run()
    H->>T: Designer, review this
    T-->>B: Incoming message
    B-)C: handler(message, history)
    C->>B: send("Designer", "Review complete")
    B->>T: Send text
    T-->>H: Designer: Review complete
```

| Message | Recipient |
| --- | --- |
| `Designer, review this` | Designer |
| `What should we do next?` | Registered default |
| `Unknown, review this` | Unknown recipient feedback |

A leading name followed by a comma addresses a participant. Names match
case-insensitively. Without an address, the default receives the message.

## ⚙️ Configuration

The client supplies the bot token, authorized chat and user IDs, and history
location. Invalid configuration or registration prevents startup.
Communication failures are reported without stopping unrelated messages.
