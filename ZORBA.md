# 🧭 Zorba · Sajelly (سجلي)

**Zorba is a way to build software with AI.** It starts with a conversation. You describe what you want and why. Zorba clarifies your intent in your own words. Once you recognize it as yours, Zorba plans the work.

## 🤝 Zorba in Sajelly (سجلي)

```mermaid
flowchart TD
    accTitle: How assistants reach Zorba
    accDescr: ChatGPT uses conversation, Claude Code uses CLAUDE.md and Codex uses AGENTS.md when configured. ZORBA.md connects engineering knowledge and project knowledge.
    chat["💬 ChatGPT<br/>Conversation"]
    claude["🟠 Claude Code<br/>CLAUDE.md"]
    codex["🔵 Codex<br/>AGENTS.md"]
    zorba["🧭 Zorba<br/>ZORBA.md"]
    engineering["🧠 Engineering knowledge<br/>ai_assistant/README.md"]
    project["📁 Project knowledge<br/>README.md"]

    chat --> zorba
    claude --> zorba
    codex --> zorba
    zorba --> engineering
    zorba --> project

    classDef chatColor fill:#164E3E,stroke:#10A37F,color:#FFFFFF,stroke-width:2px
    classDef claudeColor fill:#633C25,stroke:#DD8A47,color:#FFFFFF,stroke-width:2px
    classDef codexColor fill:#243B6B,stroke:#4677E8,color:#FFFFFF,stroke-width:2px
    classDef zorbaColor fill:#442477,stroke:#A78BFA,color:#FFFFFF,stroke-width:3px
    classDef engineeringColor fill:#5C4A20,stroke:#E9B949,color:#FFFFFF,stroke-width:2px
    classDef projectColor fill:#344D67,stroke:#81B5D9,color:#FFFFFF,stroke-width:2px

    class chat chatColor
    class claude claudeColor
    class codex codexColor
    class zorba zorbaColor
    class engineering engineeringColor
    class project projectColor
```

Claude Code and Codex reach Zorba through their entry files when configured. ChatGPT uses the conversation. Initialization generates only the registration.

## 📚 Knowledge entry points

| Knowledge | Entry point |
|---|---|
| 🧭 Engineering | [AI assistant](ai_assistant/README.md) |
| 📁 Project | [Sajelly (سجلي)](README.md) |

## 📁 Project registration

Shared work: [Planning](planning/) and [Activities](ai_assistant/activities/). In a shared activity, prefix frontend artifacts with `frontend-` (for example, `frontend-verification-report.md`). Unprefixed artifacts are shared or belong to the backend.

| Engineering role | Project artifacts |
|---|---|
| [🎯 Product Engineer](ai_assistant/roles/product.md) | [Product definition](docs/product_definition.md) |
| [📋 System Analyst](ai_assistant/roles/analysis.md) | [Requirements](docs/requirements/) |
| [🏛️ Architect](ai_assistant/roles/architecture.md) | [Architecture](docs/architecture/) |
| [📐 Designer](ai_assistant/roles/design.md) | [Backend design](backend/docs/design/), [Frontend documentation](frontend/docs/) |
| [🧪 Tester](ai_assistant/roles/testing.md) | [Requirements](docs/requirements/), [Tests](backend/test/) |
| [⚙️ Realization Engineer](ai_assistant/roles/realization.md) | [Source](backend/src/), [Tests](backend/test/), [Configuration](backend/pyproject.toml) |
| [🚀 DevOps Engineer](ai_assistant/roles/devops.md) | [Backend configuration](backend/pyproject.toml), [CI](../.github/workflows/sajelly-backend-ci.yml) |

Follow the registered engineering knowledge and the relevant project artifacts for each activity.
