# Telegram Bot: Design handover

**Role:** Senenmut (Designer) · **Date:** 2026-12-12

## 🎯 Contribution

[Telegram Bot design](../../../tools/telegram_bot/docs/design.md) defines the
public communication contract and one interaction view. Zorba registers
participants and their callbacks, including itself as the default. One
Python daemon hosts the library; engineering work stays in the client.

## 🤝 Handover

Before realization, System Analysis must align the [existing requirements](../../../tools/telegram_bot/docs/requirements.md)
and [tool definition](../../../tools/telegram_bot/README.md) with the agreed
boundary: COM-008's engineering context and COM-010/CTL-001–004 execution
control belong to Zorba, not the Telegram library. COM-002 must reflect
name-comma addressing. Clarify ordinary messages containing a comma.

After alignment and design approval, the Tester can derive scenarios from the
communication requirements. Verify callback responsiveness and durable history.
No executable changes; Mermaid rendering and runtime behavior are unverified.

## 🔗 PR

[#149](https://github.com/HUMANIAM/WebAcademy/pull/149) · Awaiting contributor review.
