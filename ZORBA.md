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
    engineering["🧠 Engineering knowledge<br/>HUMANIAM/Zorba"]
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

The project’s agent entry files point here. This registration connects only the project and Zorba. Zorba lives in its own repository, [HUMANIAM/Zorba](https://github.com/HUMANIAM/Zorba). Clone it next to this repository before engineering work:

```sh
git clone https://github.com/HUMANIAM/Zorba.git
```

## 📚 Knowledge entry points

| Knowledge | Entry point |
|---|---|
| 🧭 Engineering | [Zorba](https://github.com/HUMANIAM/Zorba/blob/main/README.md) |
| 📁 Project | [Sajelly (سجلي)](README.md) |

## 📁 Project registration

Keep epic work in [Planning](planning/README.md#folder-layout) under `epics/EPIC-xxx-name/TASK-xxx-name/`. The activity name belongs in task metadata. [Earlier records](https://github.com/HUMANIAM/Zorba/tree/main/activities) remain at their existing paths until moved. For reviews, use the descriptive part of the contribution branch as the name.

Use Sajelly’s [templates](planning/templates/README.md) for intent, epics, tasks, verification reports, role messages, handovers and reviews.

In a shared activity, prefix frontend artifacts with `frontend-` (for example, `frontend-verification-report.md`). Unprefixed artifacts are shared or belong to the backend.

| Engineering role | Project artifacts |
|---|---|
| [🎯 Product Engineer](https://github.com/HUMANIAM/Zorba/blob/main/roles/product.md) | [Product definition](docs/product_definition.md) |
| [📋 System Analyst](https://github.com/HUMANIAM/Zorba/blob/main/roles/analysis.md) | [Requirements](docs/requirements/) |
| [🏛️ Architect](https://github.com/HUMANIAM/Zorba/blob/main/roles/architecture.md) | [Architecture](docs/architecture/) |
| [📐 Designer](https://github.com/HUMANIAM/Zorba/blob/main/roles/design.md) | [Backend design](backend/docs/design/), [Frontend documentation](frontend/docs/) |
| [🧪 Tester](https://github.com/HUMANIAM/Zorba/blob/main/roles/testing.md) | [Requirements](docs/requirements/), [Tests](backend/test/) |
| [⚙️ Realization Engineer](https://github.com/HUMANIAM/Zorba/blob/main/roles/realization.md) | [Source](backend/src/), [Tests](backend/test/), [Configuration](backend/pyproject.toml) |
| [🚀 DevOps Engineer](https://github.com/HUMANIAM/Zorba/blob/main/roles/devops.md) | [Development environment](.devcontainer/README.md), [Quality gates](README.md#quality-gates), [Backend configuration](backend/pyproject.toml), [CI](.github/workflows/sajelly-backend-ci.yml) |

Follow the registered engineering knowledge and the relevant project artifacts for each activity.

## Contribution

Follow the [project expectations](README.md#contribution-expectations) and [project quality gates](README.md#quality-gates). Zorba supplies the [contribution guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/README.md), [activity contract](https://github.com/HUMANIAM/Zorba/blob/main/roles/engineering_activity.md) and [realization workflow](https://github.com/HUMANIAM/Zorba/blob/main/workflow/README.md#-realization).

Sajelly uses Zorba’s [intent](https://github.com/HUMANIAM/Zorba/blob/main/roles/intent_clarification.md), [verification report](https://github.com/HUMANIAM/Zorba/blob/main/roles/testing.md#-verification-report), [handover](https://github.com/HUMANIAM/Zorba/blob/main/contribution/handover.md) and [review](https://github.com/HUMANIAM/Zorba/blob/main/roles/reviewer.md#review-format) formats.
