## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="28" height="28" alt="🧭"> **Zorba:** [Ahmes](https://github.com/HUMANIAM/Zorba/blob/main/roles/analysis.md)  
⚙️ **Assistant:** [ChatGPT](https://chatgpt.com/)

## 🎯 Why

Enable Telegram communication with Sajelly and apply the lessons from its requirements review to the shared Analyst charter and Speech Model.

**Intent:** [Approved intent](intent.md)  
**Task:** [TASK-032](task.md)

## 📦 What

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| 🌱 Intent | **🤖 AI assistant**<br>Approved user intent for Telegram communication with Sajelly.<br>🟢 [intent.md](intent.md) |
| 📋 Plan | **📁 Project**<br>Include the feasibility experiment and its dependency; use one design document.<br>🟢 [EPIC-003/README.md](../README.md)<br>🟢 [TASK-032-telegram-communication.md](task.md)<br>🟡 [TASK-034-telegram-feasibility.md](../TASK-034-telegram-feasibility/task.md) |
| 🎯 Product | **🤖 AI assistant**<br>Approved component README: text, audio, buttons and non-blocking communication.<br>🟢 [telegram_bot/README.md](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/README.md)<br>🟢 [product.md](product.md) |
| 📐 System requirements | **🤖 AI assistant**<br>Send, receive and recover in concrete domain language.<br>🟢 [telegram_bot/docs/requirements.md](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/docs/requirements.md) |
| 📋 Analyst charter | **🤖 AI assistant**<br>Runtime stories, explicit actors, responsibilities and clarity review.<br>🟡 [analysis.md](https://github.com/HUMANIAM/Zorba/blob/main/roles/analysis.md) |
| 🎙️ Speech Model | **📁 Project**<br>Understand speech and speak supplied text; clarify actors and responsibility boundaries.<br>🟡 [speech_model.md](../../../../docs/requirements/speech_model.md) |

**Depends on:** [TASK-034: Telegram feasibility experiment](../TASK-034-telegram-feasibility/task.md). [PR #185](https://github.com/HUMANIAM/Sajelly/commit/f848709787451a1952e0870899d030261c96f90a) merged the plan; execution remains in progress.

## ❓ Open questions

| Question | Ask whom? | Answer |
|---|---|---|
| TG-001: Can Telegram render and edit the required rich message card? | Product Engineer | Confirm in TASK-034. |
| TG-003: What if Telegram accepted a send but its reply was lost? | Product Engineer | Report unknown acceptance; do not resend automatically. Confirm in TASK-034. |
| TG-002: What happens when Telegram cannot supply the audio or acknowledge a button click? | Product Engineer / Architect | Keep Telegram mechanics in the library. Determine how to report failure without losing later messages. |
| TG-002: What should the library return for other Telegram message types? | Product Engineer | No rejection policy specified. Do not silently discard them by assumption. |
| SPEECH-MODEL-001: A clear payment correction and an unclear product correction occur together. Return the clear correction or wait? | Product Engineer | Open. |
| SPEECH-MODEL-001: A user states an amount in another currency. How does the model convey it to Sajelly for validation? | Product Engineer | Open; SALE-002 owns currency validity. |

## 📝 Verification notes

- The [four speech fixtures](../../../../backend/test/data/voice_entry/audio_transcript.json) remain acceptance evidence. Agree expected names, identifying notes and permitted product normalization under [VOICE-001](../../../../docs/requirements/voice_interaction.md#voice-001--describe-one-customer). The Tester separates model accuracy from adapter correctness.
- Confirmation and persistence remain Sajelly's responsibility. The model does not calculate balances or save records. No runtime tests claimed.
- Preserve the existing speech requirement headings and IDs for inbound links. Rich layouts, button acknowledgement details and audio recovery await the Telegram experiment.
- Follow-up candidates, not part of this change: VOICE-001/004/007 use passive actions and repeat clarification/confirmation behavior; CUST-003 exposes an internal identifier; AUDIO-001 mixes the decoder's observable output contract with frame-consumption implementation details. Review separately against the charter.

## ✅ Definition of Done

- [ ] [Contribution guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [x] Product definition agreed; the library is independent of its clients.
- [ ] System requirements and acceptance conditions agreed; cover the agreed capabilities without client-specific behavior.
- [ ] Analyst charter and Speech Model requirements refined, with behavior changes and open questions reviewed.
- [ ] Expected outcome delivered and verified.
- [ ] Self-review completed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.

## 🚦 Quality gates

Document changes reviewed for wording, stable IDs, traceability and task alignment. See the PR for current CI. Runtime evidence remains pending.

<details>
<summary>🔴 Failed</summary>

See current PR.

</details>

<details>
<summary>⚪ Pending</summary>

Telegram experiment, Speech Model verification, independent review.

</details>

<details>
<summary>🔵 Running</summary>

See current PR.

</details>

<details>
<summary>🟢 Passed</summary>

See current PR.

</details>

## 🔗 Review

[PR #183](https://github.com/HUMANIAM/Sajelly/commit/b29813f9df2b0d4596a773dcfd6fcd9bd6fe4aa0). Self-review · Review tracker.

Sign-off: [ChatGPT](https://chatgpt.com/) (Zorba, Ahmes)
