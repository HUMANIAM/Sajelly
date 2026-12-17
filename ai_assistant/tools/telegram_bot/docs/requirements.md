# <img src="https://telegram.org/favicon.ico" width="28" alt=""> Telegram Bot Requirements

- [Telegram Bot Library](../README.md): [Capabilities](../README.md#-capabilities) (TG-001, TG-002), [Responsibility](../README.md#-responsibility) (TG-003).
- [Telegram Bot API](https://core.telegram.org/bots/api)

### TG-001: 📤 Send messages

**Requirement**

The client provides a message and a destination. The library sends the message to Telegram, preserving its content, formatting and buttons within [Telegram's supported formats and limits](https://core.telegram.org/bots/api#available-methods).

The library reports the result to the client.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 💬 Message | **Given** the client provides a valid text or audio message and a destination<br>**When** the client asks the library to send the message<br>**Then** Telegram accepts the original content, preserving text formatting or playable audio as applicable. | |
| 👆 Buttons | **Given** the client provides a valid message with buttons and a destination<br>**When** the client asks the library to send the message<br>**Then** Telegram accepts the message with the supplied button labels, order and action data. | |
| ✅ Success | **Given** Telegram accepts the message<br>**When** the library receives Telegram's reply<br>**Then** the client receives success and the message ID. | |

### TG-002: 📥 Receive messages and button clicks

**Requirement**

When the client asks for new messages and button clicks, the library polls Telegram.

The library passes their original content to the client with the available sender, chat, message and button click IDs. The client decides how to respond.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 💬 Message | **Given** a user sends a text or audio message<br>**When** the client asks the library for new messages and button clicks<br>**Then** the client receives the complete original message and its identifying information. | |
| 👆 Button click | **Given** a user clicks a button<br>**When** the client asks the library for new messages and button clicks<br>**Then** the client receives the button's action data and its identifying information. | |
| 📭 Nothing new | **Given** there are no new messages or button clicks<br>**When** the client asks the library for new messages and button clicks<br>**Then** the client receives an empty result without an error. | |
| 🔁 Receive once | **Given** a user sends a message or clicks a button once<br>**When** the client repeatedly asks the library for new messages and button clicks and the requests succeed<br>**Then** the client receives that message or button click once. | |

### TG-003: 🔄 Communication failures and recovery

**Requirement**

When sending or receiving fails, the library retries when safe within the configured finite timeout, following [Telegram's retry rules](https://core.telegram.org/bots/api#responseparameters).

If the library cannot complete the request, it tells the client why. The client decides what to do next.

Sending, receiving and recovery do not block other client work.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 🔌 Connection failure | **Given** Telegram is unreachable before a request is sent<br>**When** the client asks the library to send a message or receive new messages<br>**Then** the library retries until the connection is restored or the configured timeout expires. | |
| 🔄 Recovery | **Given** a failed send or receive request can be retried safely<br>**When** Telegram becomes reachable and accepts the retried request within the timeout<br>**Then** the library returns the result to the client. | |
| ⏳ Retry delay | **Given** Telegram asks the library to wait before retrying a send or receive request<br>**When** the library handles Telegram's reply<br>**Then** the library retries no earlier than Telegram permits. If the delay would exhaust the remaining time, the client receives a timeout instead. | |
| ⌛ Timeout | **Given** Telegram remains unreachable<br>**When** the client asks the library to send or receive messages<br>**Then** the client receives a timeout failure when the configured timeout expires. | |
| ❌ Rejection | **Given** Telegram permanently rejects the supplied message or destination, or a receive request<br>**When** the library receives Telegram's reply<br>**Then** the library reports why Telegram rejected the request, without retrying or silently changing the message. | |
| ❔ Unknown result | **Given** the library has sent a message to Telegram but cannot tell whether Telegram accepted it<br>**When** the library cannot obtain Telegram's reply<br>**Then** the client is told that acceptance is unknown. The library does not resend the message automatically. | |
| 🎙️ Audio unavailable | **Given** a user sends an audio message<br>**When** the client asks the library for new messages but the library cannot download the complete audio within the timeout<br>**Then** the client receives a failure instead of incomplete audio. | |
| ⚠️ Unusable reply | **Given** the client asks the library to send or receive messages<br>**When** Telegram returns a reply from which the library cannot obtain the required result<br>**Then** the library reports failure, or unknown acceptance if a sent message may have been accepted. It does not report success. | |
| ⚡ Independent work | **Given** the library is waiting for Telegram while sending, receiving or retrying<br>**When** the client performs other work<br>**Then** the client can continue that work without waiting for Telegram. | |
| 🔒 Security | **Given** sending or receiving messages fails<br>**When** the library reports or logs the failure<br>**Then** the bot token is not exposed. | |
