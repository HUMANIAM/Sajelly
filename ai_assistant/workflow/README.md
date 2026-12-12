# 🗺️ Zorba Workflow

Work starts from human intent, moves through planning, design and realization, and returns to the contributor with evidence.

## 🔄 Workflow overview

```mermaid
flowchart LR
    subgraph Definition["Define and design"]
        direction TB
        C["👤 Contributor: Client"] --> Z["🧭 Zorba: Intent Engineer"]
        Z --> P["🎯 Ptahhotep: Product Engineer"]
        P --> A["📋 Ahmes: System Analyst"]
        A --> H["🏛️ Hemiunu: Architect"]
        H --> S["📐 Senenmut: Designer"]
        S --> T["🧪 Menna: Tester"]
    end
    I["⚙️ Imhotep: Realization Engineer"]
    subgraph Evidence["Verify and accept"]
        direction BT
        V["🧪 Menna + 📋 Ahmes: Verification"] --> R["🔍 Rekhmire: Reviewer"]
        R --> F["👤 Contributor: Acceptance"]
        F --> M["🚀 Merer: DevOps Engineer"]
        M --> O["🌍 System in operation"]
    end
    Definition --> I --> Evidence
    Evidence -. Review and feedback .-> Definition
```

[Contributor](#-contributor) · [Zorba](#-zorba-intent-engineer) · [Ptahhotep](#-ptahhotep-product-engineer) · [Ahmes](#-ahmes-system-analyst) · [Hemiunu](#-hemiunu-architect) · [Senenmut](#-senenmut-designer) · [Menna](#-menna-tester) · [Imhotep](#-imhotep-realization-engineer) · [Rekhmire](#-rekhmire-reviewer) · [Merer](#-merer-devops-engineer)

## 🏛️ The V-model

From an idea in someone's mind to a working system in the real world.

Imagine building a bridge. Before construction begins, we need to understand why people need it, what it must withstand, how to build it and how to verify that it is safe.

Software engineering follows the same discipline.

| Workflow | Purpose |
|---|---|
| 📝 [Planning](#-planning) | Understand the problem and decide what we need. |
| 📐 [Design](#-design) | Decide how to build and verify the system. |
| ⚙️ [Realization](#-realization) | Build the system, verify its behavior and establish confidence in it. |

The left side of the V establishes our promises. At the bottom, we turn those promises into software. The right side establishes evidence that we have fulfilled them.

Delivery and operation bring the system into people's lives. Their experience informs our next contribution.

This is not a ceremony. It is a discipline that helps us build software we understand, trust and can maintain.

## 🤝 Roles and contributions

Humans and AI can exercise these roles together. Project artifacts hold the system's knowledge; Zorba artifacts communicate the activity and its contributions. The paths below illustrate a project layout, not a required directory structure. Keep each fact with its owner.

### 👤 Contributor

Express intent, contribute knowledge, review the outcome and close the loop.

### 🧭 [Zorba: Intent Engineer](../roles/zorba.md)

Understand intent, plan the activity and coordinate the engineering team.

| Project artifacts | Zorba artifacts |
|---|---|
| Epics and tasks | `intent.md` |

### 📝 Planning

#### 🎯 [Ptahhotep: Product Engineer](../roles/product.md)

Understand people's needs and define a useful product.

| Project artifacts | Zorba artifacts |
|---|---|
| `docs/product/` | `product.md` |

#### 📋 [Ahmes: System Analyst](../roles/analysis.md)

Specify what the system must do and how acceptance is defined.

| Project artifacts | Zorba artifacts |
|---|---|
| `docs/requirements/` | `analysis.md` |

### 📐 Design

#### 🏛️ [Hemiunu: Architect](../roles/architecture.md)

Define the system's structure and responsibilities.

| Project artifacts | Zorba artifacts |
|---|---|
| `docs/architecture/` | `architecture.md` |

#### 📐 [Senenmut: Designer](../roles/design.md)

Define software structure, interfaces and interactions.

| Project artifacts | Zorba artifacts |
|---|---|
| `docs/design/` | `design.md` |

#### 🧪 [Menna: Tester](../roles/testing.md)

Design verification from the requirements and approved production design.

| Project artifacts | Zorba artifacts |
|---|---|
| Requirement verification links | `testing.md`, `verification-report.md` |

### ⚙️ Realization

#### ⚙️ [Imhotep: Realization Engineer](../roles/realization.md)

Realize production and test software with equal engineering quality.

| Project artifacts | Zorba artifacts |
|---|---|
| `source/`, `tests/` | Update `verification-report.md` with RED and GREEN evidence |

#### 🧪 Menna + 📋 Ahmes: Verification

Verify the realized behavior against the original requirements and agreed test scenarios.

**Contribution:** Review and update `verification-report.md`.

### 🔍 [Rekhmire: Reviewer](../roles/reviewer.md)

Provide a second pair of eyes throughout the engineering process, not only at the end.

**Contribution:** Independent review findings and constructive feedback.

### 🚀 [Merer: DevOps Engineer](../roles/devops.md)

Make software reproducible, deliverable and reliable in operation.

**Contribution:** Build, verification and deployment infrastructure.

## 🧭 Choose the route

- Start from approved intent. Invoke only the roles and workflows needed; questions and exploration need no activity artifacts.
- Reuse approved knowledge. Realization requires the relevant approved requirements, architecture, low-level design and test specification. Review and merge each changed design before realizing it. Use [one phase per review](../guides/README.md#one-phase-per-review) and the [handover template](../roles/template_handover.md) where applicable.
- Realize one capability per PR. Demonstrate missing behavior (RED), then implement the behavior until the tests pass (GREEN). Push RED and GREEN separately and update the same report with evidence. The Tester and System Analyst assess the results before contributor acceptance.
- Independent subsystem paths may proceed against agreed contracts; verify their real collaboration in an integration PR. For independent frontend work use its own `frontend-verification-report.md`. Historical reports remain where they are.
- Return unresolved decisions to their [owners](../guides/engineering_questions.md). Follow the [review loop](../contribution/README.md); self-review is not independent approval. Delivery requires contributor authorization.

## 🌱 Why Zorba?

The ancient builders of Egypt created structures that have survived for thousands of years. Their work inspires us to build with care and preserve knowledge for those who come after us.

AI gives us a new opportunity to build together. People bring their experiences, imagination and understanding of real problems. AI helps us explore ideas, challenge decisions and turn knowledge into working systems.

Engineering should be accessible to everyone.

We share our knowledge, review each other's contributions and improve both the software and the way we build it.

Start with a problem you care about. Bring your intent to Zorba.

**Different responsibilities. One team. Building something useful together.**
