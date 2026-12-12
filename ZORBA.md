# <img src="ai_assistant/assets/zorba.svg" width="32" height="32" alt=""> Zorba

**Zorba is a way to build software with AI.** It starts with a conversation. You describe what you want and why. Zorba clarifies your intent in your own words. Once you recognize it as yours, Zorba plans the work.

## 📁 Zorba in Sajelly

You can start here directly or bring this page into a conversation with your assistant. Claude Code reaches it through [CLAUDE.md](CLAUDE.md), and Codex through [AGENTS.md](AGENTS.md).

```mermaid
flowchart TD
    accTitle: How a contributor reaches Zorba in Sajelly
    accDescr: You can use Claude Code, ChatGPT or Codex to reach Zorba. Zorba connects you to the AI assistant README for engineering knowledge and the Sajelly README for project artifacts.
    you(["👤 You · contributor"])
    you --> claude["Claude Code"]
    you --> chat["ChatGPT"]
    you --> codex["Codex"]
    claude -->|CLAUDE.md| zorba(["🧭 Zorba"])
    chat -->|conversation| zorba
    codex -->|AGENTS.md| zorba
    zorba --> assistant["🤖 AI assistant README"]
    zorba --> project["📁 Sajelly README"]
```

- **How does Zorba work?** Start with the shared principles in the [AI assistant README](ai_assistant/README.md), then follow the role for your task.
- **What are you building?** Explore the product, requirements, architecture, and design in the [Sajelly README](README.md).
