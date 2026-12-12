# 💬 Telegram Bot: Design

[Tool definition](../README.md) · [Requirements](requirements.md)

A Python library for text communication. The client registers participants and
their callbacks, then runs the service in its own process. The library owns
Telegram polling, message routing and chat history. It knows nothing about
engineering roles, agents, CLI commands or project files.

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

| Operation | Contract |
| --- | --- |
| `register` | Associate a unique participant name with a callback. Exactly one participant is registered as default before running. |
| `run` | Poll Telegram until stopped by the client. Deliver incoming messages only from the configured human contributor. |
| `send` | Deliver text to the configured Telegram chat, identified by the registered sender. Report delivery failure to the caller. |

`run`, `send` and callbacks are asynchronous. A long-running callback must not
block polling or sending messages. History is a chronological snapshot of the
recorded conversation, including the incoming message, and survives restarts.
Record outgoing messages on successful delivery.

## 🔄 Interaction

```mermaid
sequenceDiagram
    actor H as 👤 Human
    participant T as Telegram
    participant B as TelegramBot
    participant C as Registered client
    C->>B: register(name, handler, default)
    C->>B: run()
    H->>T: Designer, review this
    loop Poll
        B->>T: Get updates
        T-->>B: Incoming message
    end
    B-)C: handler(message, history)
    C->>B: send("Designer", "Review complete")
    B->>T: Send text
    T-->>H: Designer: Review complete
```

## 📬 Routing

| Incoming text | Recipient |
| --- | --- |
| `Designer, review this` | Registered Designer callback |
| `What should we do next?` | Registered default callback |
| `Unknown, review this` | Unknown recipient feedback; no callback |

The name before the first comma is the explicit address. Matching is
case-insensitive. Without an address, use the registered default.

## ⚙️ Configuration

Bot token, authorized Telegram chat and user IDs, and history location.
Keep the token outside source code. Invalid configuration or registration
fails before polling. Telegram or callback failures are reported without
stopping communication for other messages.

## 📁 Physical structure

`telegram_bot.py` owns the communication contract. The client owns the
callbacks and what they do. No separate communication process or broker.
