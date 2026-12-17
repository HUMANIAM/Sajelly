# <img src="https://telegram.org/favicon.ico" width="28" alt=""> Telegram communication experiment

## 🎯 Question

Can native Telegram chat support both clients' interactive workflows with direct Bot API calls and no custom frontend? Verify on a real device before finalizing the [library planning](https://github.com/HUMANIAM/WebAcademy/pull/183).

## 🧪 Setup

- Use one separate lab bot, created via [BotFather](https://t.me/BotFather), or reuse an existing dedicated test bot. Do not interrupt a running production bot.
- Run a small local Python probe using the standard library and HTTPS/JSON; no public server or webhook needed. Keep polling and callback handling in the probe, with scripted responses separate from transport mechanics.
- Read the token from a hidden prompt or environment variable. Allow only an explicitly authorized private chat. Never commit tokens, raw chat identifiers, personal records or unredacted logs.
- Keep the probe, sample payloads and run instructions here. No production imports, database, AI or extra dependencies. This is a feasibility probe, not the library implementation.

## 📋 Experiment path

| Step | Action | Observe |
|---|---|---|
| 1. Connect | Call `getMe`, send /start, poll `getUpdates`, reply with `sendMessage`. | Real request, response and private chat round trip. |
| 2. Voice | Send a short synthetic voice note; receive its file identity and retrieve bytes via `getFile`. Return prerecorded synthetic audio with `sendVoice` or `sendAudio`. | Audio arrives intact and plays in Telegram. |
| 3. Card | Send the Sajelly fixture as one `sendRichMessage` with RTL formatting, product icons, table, aligned payments and action buttons. | Readability, layout, theme and rendering on the target device. |
| 4. Interaction | Receive and acknowledge button callbacks; play a fixed summary, send text/voice correction, update the card, confirm or cancel on separate runs. | Callback payload and message identity, correct new state, no real save. Compare editing the card with sending a new reply if needed. |
| 5. Zorba | Send a scripted engineering handover with approve/request changes actions. Receive a button click and a text response. | Same communication mechanics, different client content. |
| 6. Failure | Exercise an invalid request and a bounded network timeout (e.g. local disconnect). Record actual error and recovery behavior. | Known failure vs uncertain send outcome; client can decide what next. No blind resend. |

## 📦 Static examples

**Sajelly.** Use the synthetic customer name "عميل تجريبي". Three products: فرن متر (7,500 EGP), فرن ٦٠ × ٧٠ (4,500 EGP), شواية (6,000 EGP), quantity one each. Payments 10,000 and 2,000 EGP. Total 18,000; paid 12,000; remaining 6,000. On the fixed correction "الدفعة الثانية ٣٠٠٠", or its synthetic recorded equivalent, return a predefined corrected card: paid 13,000; remaining 5,000. A fresh run exercises cancel. All actions are simulated; no business writes. Playback returns prerecorded synthetic Egyptian Arabic audio, not generated speech. 

**Zorba.** "TASK-LAB: Review Telegram communication. Status: awaiting review. Evidence: sample message received." Buttons: Approve / Request changes. Return a fixed acknowledgement or prompt for a review comment. No real PR operation or agent invocation.

### Visual reference

<img src="account-card.webp" width="310" alt="Sajelly concept: Arabic product table, separate payments, aligned totals, playback, correction, confirm and cancel buttons, native chat composer">

This contributor-provided concept is the desired layout, not evidence of Telegram rendering. Use the existing chat composer. No Mini App or custom CSS. Compare native rich-message tables and colored buttons against it; capture differences. A smaller preview of the provided image is retained here.

## 📚 Guided reading

Use the relevant reference when executing each step, not the whole API in advance. Official Bot API 10.5 checked on 2026-12-13.

- [Bot setup tutorial](https://core.telegram.org/bots/tutorial)
- [Bot capabilities](https://core.telegram.org/bots)
- [Bot API: getMe](https://core.telegram.org/bots/api#getme)
- [Receiving updates](https://core.telegram.org/bots/api#getupdates)
- [Sending text](https://core.telegram.org/bots/api#sendmessage)
- [Voice](https://core.telegram.org/bots/api#sendvoice), [audio](https://core.telegram.org/bots/api#sendaudio), [file retrieval](https://core.telegram.org/bots/api#getfile)
- [Rich messages](https://core.telegram.org/bots/api#sendrichmessage) and [formatting](https://core.telegram.org/bots/api#rich-message-formatting-options)
- [Inline buttons](https://core.telegram.org/bots/api#inlinekeyboardbutton), [rich message buttons](https://core.telegram.org/bots/api#richmessagebutton), [callback query](https://core.telegram.org/bots/api#callbackquery) and [acknowledgement](https://core.telegram.org/bots/api#answercallbackquery)
- [Editing a message](https://core.telegram.org/bots/api#editmessagetext)
- [API errors and responses](https://core.telegram.org/bots/api#making-requests), [retry_after](https://core.telegram.org/bots/api#responseparameters)

[RichTextDemoBot](https://t.me/RichTextDemoBot) is an optional UI exploration. [Mini Apps](https://core.telegram.org/bots/webapps) are a reference for future needs, not part of this experiment.

### Existing project knowledge

- [Speech Entry experiment](../../../EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments/README.md): precedent for isolated probes and reusable evidence.
- [Voice entry fixtures](../../../../../backend/test/data/voice_entry/audio_transcript.json): synthetic data pattern and existing recordings for input. These fixtures do not include individual product prices or payments, so the visual example above is a separate synthetic fixture.
- [FakeAudioModel](../../../../../backend/src/speech_entry/fake_audio_model.py): scripted response contract. Its methods are currently unimplemented; do not invoke it or depend on the production backend.
- [Sajelly product definition](../../../../../docs/product_definition.md#customer-entry): review, correction, confirmation and cancellation semantics.

## 📝 Experiment log

| Hypothesis | Result | Decision |
|---|---|---|
| Text and voice can travel both ways. | Not run | Pending |
| One native rich message can present the review card and receive actions. | Not run | Pending |
| Both client examples can use the same transport mechanics. | Not run | Pending |
| Failures and timeouts are visible to the caller. | Not run | Pending |

For each run, retain the command, bot API version, client/platform, sanitized request/response, screenshot or observed result and any limitation. Keep unsuccessful attempts and distinguish documented capability from observed behavior. Carry reusable examples and decisions into TASK-032; do not promote experimental code without the production design and review.

**Current status:** In progress. Plan approved; no live bot calls or implementation yet.
