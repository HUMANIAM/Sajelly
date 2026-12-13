# Telegram Bot: System Requirements

[Product definition](../README.md) · [Approved intent](../../../activities/feature/telegram-bot/intent.md) · [Telegram Bot API](https://core.telegram.org/bots/api) (10.5, consulted 2026-12-13)

**Status:** Draft. Finalize after [TASK-034](../../../../planning/tasks/TASK-034-telegram-feasibility.md) establishes feasibility, including native rich messages.

A client-independent communication adapter. Communication does not block unrelated client work. Telegram owns protocol constraints; the client owns content, state and application policy. The library uses the configured bot identity and keeps its credentials out of returned errors and diagnostic output.

### TG-001: Send messages

**Product reference:** [Capabilities](../README.md#-capabilities).

**Requirement**

Given a destination and client-provided text or audio, optionally with inline callback buttons, send the content through Telegram without adding, removing or interpreting it. Preserve the supplied text, audio content, button labels, arrangement and action data. Telegram defines supported content formats and limits ([sendMessage](https://core.telegram.org/bots/api#sendmessage), [sendAudio](https://core.telegram.org/bots/api#sendaudio), [sendVoice](https://core.telegram.org/bots/api#sendvoice), [InlineKeyboardButton](https://core.telegram.org/bots/api#inlinekeyboardbutton)).

Return success and the Telegram message identity only when Telegram confirms acceptance. Report failures under TG-003. Acceptance by Telegram does not guarantee that a person has read or played the message.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Text | **Given** valid text and destination **When** sent **Then** Telegram accepts the original content, without library-added prefixes, truncation or splitting. | — |
| Audio | **Given** supported audio and destination **When** sent **Then** Telegram accepts playable audio preserving the supplied content. | — |
| Buttons | **Given** valid content and inline callback buttons **When** sent **Then** the message has the supplied button labels, arrangement and action data. | — |
| Successful send | **Given** Telegram accepts a send **When** the operation completes **Then** the client receives success and the returned message identity. | — |
| Invalid request | **Given** content or a destination rejected by Telegram **When** sent **Then** report failure without silently changing the request or claiming success. | — |

### TG-002: Receive messages and interactions

**Product reference:** [Capabilities](../README.md#-capabilities).

**Requirement**

Receive updates using [Telegram long polling](https://core.telegram.org/bots/api#getupdates). Return supported events to the client with the original content and Telegram-provided identities needed to identify the event, sender and chat/message where available. Retrieve audio content internally ([getFile](https://core.telegram.org/bots/api#getfile)); return the received bytes, not a token-bearing download link. Preserve callback data as received and acknowledge the callback at the Telegram protocol level without confirming any application action ([CallbackQuery](https://core.telegram.org/bots/api#callbackquery)).

An empty successful poll returns no events. Unsupported updates produce no application events. Do not acknowledge supported updates as consumed before their content is available and handed to the client. Do not replay already handed-over updates during normal polling in the same running instance. No durable or exactly-once delivery guarantee across restarts; Telegram retains pending updates for at most 24 hours. Communication failures follow TG-003.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Text received | **Given** a text message available to the bot **When** polled **Then** the client receives its original text and available Telegram identities. | — |
| Audio received | **Given** an audio or voice message downloadable under Telegram's limits **When** polled **Then** the client receives its audio bytes and available Telegram identities, with no decoding or interpretation. | — |
| Button clicked | **Given** a callback button is pressed **When** its update is received **Then** the client receives its original action data and available identities, and Telegram's click indicator is acknowledged without a business confirmation. | — |
| No update | **Given** a successful poll with no supported updates **When** it completes **Then** return no events, not a communication error. | — |
| Unsupported update | **Given** an update outside the product capabilities **When** received **Then** no application event is returned for it; supported updates remain receivable. | — |
| Poll progression | **Given** a supported update already handed to the client **When** polling continues in the same running instance **Then** that update is not returned again in normal operation. | — |
| Audio retrieval failure | **Given** a received audio update whose content cannot be retrieved within the operation's recovery budget **When** reception fails **Then** report the failure without presenting incomplete audio as success or acknowledging the undelivered update as consumed. | — |

### TG-003: Communication recovery

**Product reference:** [Responsibility](../README.md#-responsibility).

**Requirement**

Use a finite configured timeout for each communication operation, including recovery attempts. Retry recoverable communication failures within that budget when repetition is safe, and honor Telegram's [retry_after](https://core.telegram.org/bots/api#responseparameters) delay. If recovery exhausts the budget, report a timeout. Report definitive rejections and unrecoverable failures without unnecessary retries. If a send may have been accepted but its response is unavailable, report an uncertain delivery outcome rather than blindly resending. Never report success without a usable result; error information must not disclose bot credentials.

A normal long-poll expiry with a successful empty response is not a communication failure. Recovery must not acknowledge undelivered receive events.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Temporary connection failure | **Given** a safely repeatable operation and a recoverable communication failure **When** connectivity returns within the timeout **Then** the operation completes and reports its actual outcome. | — |
| Rate limiting | **Given** a retryable Telegram rejection with a retry delay **When** recovering **Then** no retry occurs before the specified delay or beyond the remaining timeout. | — |
| Timeout | **Given** recoverable failures persist until the configured timeout **When** the budget expires **Then** return a timeout error without reporting success. | — |
| Definitive rejection | **Given** invalid credentials or a non-recoverable rejection **When** received **Then** report the failure without retrying it. | — |
| Unknown send outcome | **Given** a send may have reached Telegram but its acceptance cannot be established **When** its response is lost **Then** report uncertain delivery without automatically resending. | — |
| Unusable response | **Given** Telegram returns an unusable response **When** the result cannot be established **Then** report failure or uncertain delivery as applicable, never successful content. | — |
| Credential protection | **Given** a communication failure involving a bot credential **When** reporting the failure **Then** no credential appears in returned errors or diagnostics. | — |

**Verification:** All acceptance conditions remain unverified. Experiment results inform planning; test design and implementation follow planning acceptance.
