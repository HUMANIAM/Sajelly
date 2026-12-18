# 🏛️ Architecture handover

[Architecture](https://github.com/HUMANIAM/Zorba/blob/main/tools/telegram_bot/docs/architecture.md) separates transport/history, daemon orchestration and the coding agent in one process. No broker or application backend changes. The standard library meets the small transport and persistence need. Live service and sandbox behavior remain unverified.
