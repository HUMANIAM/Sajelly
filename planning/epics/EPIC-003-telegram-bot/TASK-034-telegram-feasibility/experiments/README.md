# <img src="https://telegram.org/favicon.ico" width="28" alt=""> Telegram communication experiment

## 🎯 Question

Can native Telegram chat support both clients' interactive workflows with direct Bot API calls and no custom frontend? Verify on a real device before finalizing the [library planning](https://github.com/HUMANIAM/Sajelly/commit/b29813f9df2b0d4596a773dcfd6fcd9bd6fe4aa0).

## 🧪 Setup

- Use one separate lab bot, created via [BotFather](https://t.me/BotFather), or reuse an existing dedicated test bot. Do not interrupt a running production bot.
- Run a small local Python probe using the standard library and HTTPS/JSON; no public server or webhook needed. Keep polling and callback handling in the probe, with scripted responses separate from transport mechanics.
- Read the token from a hidden prompt or environment variable. Allow only an explicitly authorized private chat. Never commit tokens, raw chat identifiers, personal records or unredacted logs.
- Keep the probe, sample payloads and run instructions here. No production imports, database, AI or extra dependencies. This is a feasibility probe, not the library implementation.

## ▶️ Try it on your phone

In about 15 minutes, you talk to Sajelly in your own Telegram app: speak a customer entry, see the account card and hear its summary, correct it by voice or text, and confirm. The point is not a test result. It is how it feels: would a shop owner trust this, and could we take it to production?

You need Telegram on your phone, Python 3.11 or later and this repository. Nothing else to install.

### 1. 🤖 Create the bot (once, on your phone)

1. Open [BotFather](https://t.me/BotFather), Telegram's official bot for creating bots, and press **Start**.
2. Send `/newbot`.
3. **Name:** what people see, for example `zorba-ai`.
4. **Username:** must end in `bot` and use only letters, digits and `_`, for example `zorba_ai_bot`. If it is taken, try `zorba_ai_<yourname>_bot`.
5. BotFather replies with the bot's **key**, which looks like `123456789:AAH...`. Treat it like a password: never share or commit it. If it leaks, send `/revoke` to BotFather for a new one.

Now go to your computer.

### 2. 💻 Get the code (once)

```bash
git fetch origin
git switch test/telegram-bot/feasibility-probe
cd Sajelly/planning/epics/EPIC-003-telegram-bot/TASK-034-telegram-feasibility/experiments
python --version        # 3.11 or later
```

The CLI uses only Python's standard library; a virtual environment is optional.

### 3. 🔑 Give the CLI the key

| Way | How | When |
|---|---|---|
| 🔒 Hidden prompt | Run the CLI without a key. It asks `Key:`; paste the key (nothing appears) and press Enter. | Simplest; nothing is stored. |
| 🌱 Environment variable | Set `TELEGRAM_BOT_TOKEN` once per terminal (below). | Several runs in a row. |
| ⌨️ Command line | `--telegram_key <key>` | Works, but the key stays in your shell history. |

```bash
# Git Bash, macOS or Linux: -s hides what you type
read -rsp "Key: " TELEGRAM_BOT_TOKEN; export TELEGRAM_BOT_TOKEN; echo
```

```powershell
# PowerShell (Windows PowerShell 5.1 or PowerShell 7); input shows as *
$env:TELEGRAM_BOT_TOKEN = [Net.NetworkCredential]::new("", (Read-Host "Key" -AsSecureString)).Password
```

On Windows, Git Bash's window may show the key or hang at the hidden prompt. Use PowerShell, or set the variable with `read -rsp` as above.

### 4. 👋 First run: let Zorba find you

```bash
python telegram_bot_cli.py --entry ~/sajelly-entry
```

1. The CLI prints a link to your bot. Open it on your phone and press **Start** (or send "hi" if you pressed Start before).
2. The bot answers **👋 Zorba is connected.** The CLI prints `TELEGRAM_CHAT_ID=<number>`. Set it like the key (`export TELEGRAM_CHAT_ID=<number>` or `$env:TELEGRAM_CHAT_ID = "<number>"`): from then on, the bot writes to you first as soon as the CLI starts.
3. The bot asks for two voice notes. Record them in Telegram, in Egyptian Arabic, with synthetic data only. For example:
   - **Summary:** «العميل عميل تجريبي. فرن متر بسبعة آلاف وخمسمية، فرن ستين في سبعين بأربعة آلاف وخمسمية، وشواية بستة آلاف. الإجمالي تمنتاشر ألف، المدفوع اتناشر ألف، والباقي ستة آلاف.»
   - **Correction reply:** «تمام، الدفعة التانية بقت تلات آلاف. المدفوع تلتاشر ألف، والباقي خمسة آلاف.»

   They are saved as `summary.ogg` and `correction.ogg` in the entry folder and reused next time. Delete one to record it again.
4. The bot says **👋 Zorba is ready.** Now try Sajelly.

### 5. 🧾 Try Sajelly

| You do | You should see |
|---|---|
| Speak or write any customer entry | The account card, right to left: 🟡 draft status, one table with products, payments and balance, each line with an icon, and one button, ✅ confirm. Right below it, the summary voice note: play it with Telegram's player. |
| Correct by voice or text, at any time | The card closes as corrected ✏️. A new card follows, the changed payment marked ✏️ (paid 13,000, remaining 5,000), then the correction reply. |
| ✅ | The card shows 🟢 تم الحفظ with a ➕ عميل جديد button, and a message invites the next customer. Speak or write it, or press ➕ first. |
| Nothing | The card stays a draft, waiting. There is no cancel: an entry nobody confirms is never recorded. |

Nothing is understood by a model and nothing is saved in Sajelly: every correction gives the same scripted card. What you send is kept in `~/sajelly-entry/received/` with a log of the Telegram calls, without names or IDs. Ctrl+C stops the CLI.

### 6. 📝 Share what you felt

Take screenshots of the card on your phone. Then note in the [experiment log](#-experiment-log), in your own words: Can you read the card at a glance? Is the audio where you expect it? Do the buttons feel natural? What would stop a shop owner from using it?

### 🛟 If something goes wrong

| The CLI says | Do this |
|---|---|
| `Stopped: ... (401)` or `(404)` | The key is wrong. Copy it again from BotFather. |
| `Stopped: ... (409)` | Another copy of the CLI is running with this key. Stop it. |
| `Stopped: ... (403)` or `chat not found` | Press **Start** in your bot, then check `TELEGRAM_CHAT_ID`. |
| `Rejected ... Bad Request: ...` when a card is sent | Telegram refused part of the card. Paste the line in the PR: the card's field names are not yet confirmed. |

## 🧱 Structure

The probe is shaped like the library so its lessons carry into production. Each file has one responsibility and knows only the one below it.

| File | Responsibility | Knows |
|---|---|---|
| [`telegram_api.py`](telegram_api.py) | HTTPS calls to the Bot API. Classifies failures as TG-003 does: rejected, timed out, unknown acceptance, unusable reply. Retries only what cannot deliver twice; honors `retry_after`. | Telegram's wire format and key |
| [`channel.py`](channel.py) | The client boundary: send (TG-001), receive each update once (TG-002), replace, acknowledge a click, fetch voice. Translates neutral messages (heading, table, buttons, tone, right-to-left) to rich messages and back. | Bot API methods, not their meaning |
| [`sajelly.py`](sajelly.py) | Sajelly's scripted review with the static example below. No model: every correction yields the same corrected card. | Only `channel.py` |
| [`telegram_bot_cli.py`](telegram_bot_cli.py) | Greets your chat, asks for missing recordings, serves one private chat, saves what it sends and records evidence. | Everything, for the experiment only |

Not covered by design: the CLI is synchronous, so TG-003's independent client work is a library decision. Serving only one chat is the CLI's choice, not yet a library rule. The Zorba handover and the deliberate failure cases of steps 5 and 6 are not in this probe.

The rich message fields follow the Bot API reference as read on 2026-12-13. The first run accepted the `heading`, `paragraph`, `table` and `buttons` blocks and cell `align` and `valign`. The second run accepted `colspan` section rows and `marked` highlighted amounts. A rejection prints the field Telegram refused.

## 📋 Experiment path

| Step | Action | Observe |
|---|---|---|
| 1. Connect | Call `getMe`, send /start, poll `getUpdates`, reply with `sendMessage`. | Real request, response and private chat round trip. |
| 2. Voice | Send a short synthetic voice note; receive its file identity and retrieve bytes via `getFile`. Return prerecorded synthetic audio with `sendVoice` or `sendAudio`. | Audio arrives intact and plays in Telegram. |
| 3. Card | Send the Sajelly fixture as one `sendRichMessage` with RTL formatting, product icons, table, aligned payments and action buttons. | Readability, layout, theme and rendering on the target device. |
| 4. Interaction | Receive and acknowledge the confirm callback; send a text or voice correction, close the old card and send the corrected one; confirm. | Callback payload and message identity, correct new state, no real save. Compare editing the card with sending a new reply if needed. |
| 5. Zorba | Send a scripted engineering handover with approve/request changes actions. Receive a button click and a text response. | Same communication mechanics, different client content. |
| 6. Failure | Exercise an invalid request and a bounded network timeout (e.g. local disconnect). Record actual error and recovery behavior. | Known failure vs uncertain send outcome; client can decide what next. No blind resend. |

## 📦 Static examples

**Sajelly.** Use the synthetic customer name "عميل تجريبي". Three products: فرن متر (7,500 EGP), فرن ٦٠ × ٧٠ (4,500 EGP), شواية (6,000 EGP), quantity one each. Payments 10,000 and 2,000 EGP. Total 18,000; paid 12,000; remaining 6,000. On the fixed correction "الدفعة الثانية ٣٠٠٠", or its synthetic recorded equivalent, return a predefined corrected card: paid 13,000; remaining 5,000. All actions are simulated; no business writes. Playback returns prerecorded synthetic Egyptian Arabic audio, not generated speech. 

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
| One native rich message can present the review card and receive actions. | 2026-12-14, contributor's device: the right-to-left card rendered with bordered tables, shaded headers and colored buttons; the summary voice note played. [Screenshot](evidence/2026-12-14-card-first-run.png). | Keep one native rich message. Contributor, as the user: one button (✅ confirm) and corrections by voice or text, since not confirming leaves a draft; the voice note follows the card; the card must be visual and wide, with icons, for people who cannot read. Applied in the next revision; awaiting the rerun. |
| A visual card with one button serves a user who cannot read. | 2026-12-14, contributor's device: one wide table with full-width sections, an icon on every line and the highlighted balance rendered; ✅ closed the card. [Screenshot](evidence/2026-12-14-card-confirmed.png). | Contributor: after ✅, say the entry was saved (ENTRY-004, DRAFT-005) and invite the next one, to keep a user entering many customers in the loop. Applied in the next revision; awaiting the rerun. |
| Both client examples can use the same transport mechanics. | Not run | Pending |
| Failures and timeouts are visible to the caller. | Not run | Pending |

For each run, retain the command, bot API version, client/platform, sanitized request/response, screenshot or observed result and any limitation. Keep unsuccessful attempts and distinguish documented capability from observed behavior. Carry reusable examples and decisions into TASK-032; do not promote experimental code without the production design and review.

**Current status:** In progress. CLI ready; no live bot calls yet. The contributor runs it with the lab bot and records the results above.
