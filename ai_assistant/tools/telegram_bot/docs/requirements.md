# <img src="https://telegram.org/favicon.ico" width="28" alt=""> Telegram Bot Requirements

A client sends a message. A user receives it and responds with text, audio or a button click. The library carries messages and responses between them.

- [Telegram Bot Library](../README.md)
- [Telegram Bot API](https://core.telegram.org/bots/api)

### TG-001: 📤 Send messages

**Product:** [Capabilities](../README.md#-capabilities).

**Requirement**

Send the client's text or audio to the requested chat using the configured bot. Preserve content, formatting and interactive buttons, including their labels, order and action data.

A rich message can contain text, icons, a table and interactive buttons in one card. Preserve the layout supplied by the client within Telegram's [supported formatting](https://core.telegram.org/bots/api#rich-messages).

Follow Telegram's supported message formats and limits.

Report success and the message identity when Telegram accepts the message. This does not mean the user has read or played it. Report failures through TG-003.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Text | **Given** valid text and a destination<br>**When** the client sends it<br>**Then** Telegram accepts the original text and formatting. | |
| Audio | **Given** supported audio and a destination<br>**When** the client sends it<br>**Then** Telegram accepts playable audio with the original content. | |
| Buttons | **Given** a message with supported interactive buttons<br>**When** the client sends it<br>**Then** Telegram accepts the supplied labels, order and action data. | |
| Rich message | **Given** a supported card with text, icons, a table and buttons<br>**When** the client sends it<br>**Then** Telegram accepts one card with the supplied content, layout and actions. | |
| Success | **Given** Telegram accepts a message<br>**When** sending completes<br>**Then** the client receives success and the message identity. | |
| Rejection | **Given** Telegram rejects the content or destination<br>**When** the client sends the message<br>**Then** the client receives the failure without silent changes to the message. | |

### TG-002: 📥 Receive messages and actions

**Product:** [Capabilities](../README.md#-capabilities).

**Requirement**

Receive text, audio and button clicks addressed to the configured bot. Return the original content and available event, sender, chat and message identities to the client.

Return complete audio content, not a download link. Acknowledge button clicks to Telegram without deciding what the action means.

Ignore unsupported events. Report no events when nothing arrives. Do not mark an event as received before handing its complete content to the client. Do not deliver it twice during normal operation in the same running instance.

Delivery across restarts is not guaranteed. Telegram retains pending [updates](https://core.telegram.org/bots/api#getting-updates) for at most 24 hours. Report communication failures through TG-003.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Text | **Given** a text message arrives<br>**When** the library receives it<br>**Then** the client receives the original text and available identities. | |
| Audio | **Given** a supported audio or voice message arrives<br>**When** the library receives it<br>**Then** the client receives the complete original audio and available identities. | |
| Button click | **Given** a user presses a callback button<br>**When** the library receives the click<br>**Then** the client receives its action data and available identities; Telegram's click indicator clears. | |
| No messages | **Given** no supported events arrive<br>**When** reception completes normally<br>**Then** the client receives no events, not an error. | |
| Unsupported event | **Given** an unsupported event arrives<br>**When** the library receives it<br>**Then** the event is ignored and supported events remain receivable. | |
| Repeated event | **Given** an event has already been handed to the client<br>**When** normal reception continues in the same running instance<br>**Then** the event is not delivered again. | |
| Audio unavailable | **Given** audio cannot be retrieved within the configured timeout<br>**When** reception fails<br>**Then** the client receives a failure, not incomplete audio; the undelivered event is not marked received. | |

### TG-003: 🔄 Recover and report failures

**Product:** [Responsibility](../README.md#-responsibility).

**Requirement**

Sending, receiving and recovery must not block unrelated client work.

Retry temporary failures when safe, within the configured finite timeout, including all attempts and waiting. Respect Telegram's [retry delay](https://core.telegram.org/bots/api#responseparameters).

Report a timeout when recovery runs out of time. Report permanent failures without retrying. If Telegram may already have accepted a message, report the uncertain outcome instead of sending it again.

Never report success without a usable result or mark an undelivered event received. Keep bot credentials out of errors and diagnostic output.

The client decides what to do after a failure.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Non-blocking communication | **Given** a communication operation is waiting for Telegram<br>**When** the client performs unrelated work<br>**Then** that work can proceed while communication is pending. | |
| Temporary failure | **Given** a safely repeatable operation fails temporarily<br>**When** communication recovers within the timeout<br>**Then** the operation succeeds and the client receives its result. | |
| Rate limit | **Given** Telegram requests a retry delay<br>**When** the library retries<br>**Then** it waits at least that delay and stays within the configured timeout. | |
| Timeout | **Given** a temporary failure persists<br>**When** the configured timeout expires<br>**Then** the client receives a timeout, not success. | |
| Permanent failure | **Given** Telegram definitively rejects a request<br>**When** the library receives the rejection<br>**Then** the client receives the failure without retries. | |
| Uncertain send | **Given** Telegram may have accepted a message<br>**When** its response is lost<br>**Then** the client receives an uncertain outcome and the message is not automatically resent. | |
| Unusable response | **Given** Telegram returns an unusable result<br>**When** the operation completes<br>**Then** the client receives failure or an uncertain outcome, not success. | |
| Credentials | **Given** communication fails<br>**When** the library reports the failure<br>**Then** errors and diagnostic output do not expose bot credentials. | |
