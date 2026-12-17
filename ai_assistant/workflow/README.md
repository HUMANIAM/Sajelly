# 🗺️ Zorba Workflow

Work starts from human intent and returns to the contributor with evidence. [Zorba](../roles/zorba.md) agrees the task, activity, relevant roles and [execution mode](../README.md#execution-modes) with the contributor. The overview is the complete production workflow, not a mandatory sequence for every activity.

## 🔄 Workflow overview

```mermaid
block-beta
    columns 15
    C["👤 Contributor: Client"]:3 space O["🌍 System in operation"]:3 space M["🚀 Merer: Delivery"]:3 space F["👤 Contributor: Reviewer"]:3
    Z["🌱 Intent and plan"]:3 space:9 R["🔍 Rekhmire: Review"]:3
    space P["🎯 Ptahhotep: Product definition"]:3 space:11
    space:2 A["📋 Ahmes: Requirements analysis"]:3 space:10
    space:3 H["🏛️ Hemiunu: Architecture"]:3 space:9
    space:4 S["📐 Senenmut: Production design"]:3 space:2 V["🧪 Menna + 📋 Ahmes: Verification"]:4 space:2
    space:5 T["🧪 Menna: Test design"]:3 space:7
    space:6 I["⚙️ Imhotep: Software realization"]:3 space:6

    C --> Z
    Z --> P
    P --> A
    A --> H
    H --> S
    S --> T
    T --> I
    I --> V
    V --> R
    R --> F
    F --> M
    M --> O
    O -- "Feedback" --> C
```

[Contributor](#-contributor) · [Intent and plan](#-intent-and-plan) · [Ptahhotep](#-ptahhotep-product-definition) · [Ahmes](#-ahmes-requirements-analysis) · [Hemiunu](#-hemiunu-architecture) · [Senenmut](#-senenmut-production-design) · [Menna](#-menna-test-design) · [Imhotep](#-imhotep-software-realization) · [Rekhmire](#-rekhmire-review) · [Merer](#-merer-delivery)

## 🏛️ The V-model

From an idea in someone's mind to a working system in the real world.

### 🌉 From human intent to a safe bridge

> I live on one side of a river. Every day, I need to reach the other side. I want a safe and reliable way to cross.

This is the intent. Now the team works together to turn it into reality.

| Who | Contribution |
|---|---|
| 👤 **Contributor** | Expresses the need to cross the river. |
| 👥 **Contributor and relevant roles** | Clarify the goal and plan the work. |
| 🎯 **Ptahhotep** | Defines who will use the bridge and for what purpose. |
| 📋 **Ahmes** | Establishes what the bridge must withstand and guarantee. |
| 🏛️ **Hemiunu** | Defines the structure of the bridge. |
| 📐 **Senenmut** | Designs its individual parts and their connections. |
| 🧪 **Menna** | Defines how its safety will be verified. |
| ⚙️ **Imhotep** | Realizes the approved designs. |
| 🧪 **Menna & Ahmes** | Verify that the bridge fulfils its promises. |
| 🔍 **Rekhmire** | Independently assesses the work and evidence. |
| 🚀 **Merer** | Brings the accepted bridge into service and supports its operation. |
| 👤 **Contributor** | Safely crosses the river. |

The bridge is no longer an idea. It is part of people's lives.

| Workflow | Purpose |
|---|---|
| 📝 [Planning](#-planning) | Understand the need and what we must guarantee. |
| 📐 [Design](#-design) | Decide how to build and verify it. |
| ⚙️ [Realization](#-realization) | Build it and gather evidence that it fulfils its promises. |

The left side of the V establishes our promises. At the bottom, we realize them. The right side establishes evidence that we have fulfilled them. After acceptance and authorized delivery, people can use the system; their experience informs our next contribution.

Software engineering follows the same discipline. This is not a ceremony.

## 🤝 Roles and contributions

Humans and AI can exercise these roles together. The Egyptian names symbolize modern engineering responsibilities. The project owns both its system knowledge and its activity records. The project’s `ZORBA.md` identifies where each belongs. Filenames below illustrate the default formats; use the project’s registered layout and templates.

### 👤 Contributor

Express intent as the client, contribute as an engineer, and review and accept the outcome. The same contributor closes the loop. [How to contribute](#-how-to-contribute).

### 🌱 Intent and plan

[Zorba](../roles/zorba.md) owns intent and task agreement; specialists can help. Agree the smallest scope and the evidence needed to satisfy both the contributor and the engineers.

| Project knowledge or plans | Activity records |
|---|---|
| Epics and tasks | `intent.md` |

### 📝 Planning

#### 🎯 [Ptahhotep: Product definition](../roles/product.md)

Understand people's needs and define a useful product.

| Project knowledge or plans | Activity records |
|---|---|
| Product definition | `product.md` |

#### 📋 [Ahmes: Requirements analysis](../roles/analysis.md)

Specify what the system must do and how acceptance is defined.

| Project knowledge or plans | Activity records |
|---|---|
| System requirements | `analysis.md` |

### 📐 Design

#### 🏛️ [Hemiunu: Architecture](../roles/architecture.md)

Define the system's structure and responsibilities.

| Project knowledge or plans | Activity records |
|---|---|
| Architecture | `architecture.md` |

#### 📐 [Senenmut: Production design](../roles/design.md)

Define software structure, interfaces and interactions.

| Project knowledge or plans | Activity records |
|---|---|
| Component design | `design.md` |

#### 🧪 [Menna: Test design](../roles/testing.md)

Design verification from the requirements and approved production design.

| Project knowledge or plans | Activity records |
|---|---|
| Requirement verification links | `testing.md`, `verification-report.md` |

### ⚙️ Realization

#### ⚙️ [Imhotep: Software realization](../roles/realization.md)

Realize production and test software with equal engineering quality.

| Project knowledge or plans | Activity records |
|---|---|
| Source and tests | Update `verification-report.md` with RED and GREEN evidence |

#### 🧪 Menna + 📋 Ahmes: Verification

Verify the realized behavior against the original requirements and agreed test scenarios.

**Contribution:** Review and update `verification-report.md`.

### 🔍 [Rekhmire: Review](../roles/reviewer.md)

Provide a second pair of eyes throughout the engineering process, not only at the end.

**Contribution:** Independent review findings and constructive feedback.

### 🚀 [Merer: Delivery](../roles/devops.md)

Make software reproducible, deliverable and reliable in operation.

**Contribution:** Build, verification and deployment infrastructure.

## 🤝 How we work

We build software together, one reviewed contribution at a time. Start from the approved intent and task, reuse existing knowledge and involve only the roles needed. Select phases by activity and risk. The production workflow below applies where needed; an isolated experiment can use existing design, direct realization and a concise observation or smoke check instead of new formal artifacts. Do not integrate experimental work into production without a new agreed scope and applicable verification. Each role hands over its contribution to the next, using the [handover](../contribution/handover.md) where applicable.

### 📝 Planning: agree on the promise

Ptahhotep and Ahmes turn the intent into an agreed product definition and software requirements. Review and approve the changed artifacts in focused PRs before dependent work begins.

### 📐 Design: prepare to build and verify

Hemiunu defines the architecture, Senenmut designs the production software, and Menna designs the tests against the requirements and approved production design. Review and merge each needed design PR before writing the software. Test design produces the verification report with planned test scenarios, not executable tests.

### ⚙️ Realization: build and verify

Imhotep realizes one software capability per PR, using the approved requirements, architecture, production design and test design.

- 🔴 **RED:** Write the software contracts and executable tests. Run them to demonstrate the missing behavior; existing working behavior should still pass.
- 🟢 **GREEN:** Implement the behavior and run the tests and quality gates. Push RED and GREEN separately and update the same verification report with actual results.
- ✅ **Verification:** Menna and Ahmes assess the tests and evidence against the agreed requirements. The contributor reviews and accepts the contribution or returns feedback.

Independent subsystem paths can proceed against agreed contracts. Verify their collaboration in an integration PR. Keep verification evidence identifiable for each independently developed subsystem.

### 🚀 Delivery and operation

After contributor acceptance and authorization, Merer enables delivery and operation. Feedback from real use becomes the next intent.

Follow [one phase per review](../guides/README.md#one-phase-per-review) and the [review loop](../contribution/README.md). Rekhmire can independently assess work throughout; self-review is not approval. Return unresolved decisions to their [owners](../guides/engineering_questions.md). Questions and informal exploration need no activity artifacts; an experiment that changes artifacts follows the activity contract.

## 🙋 How to contribute

You are a contributor whenever you bring a problem, an idea, a question or a piece of engineering knowledge. You can contribute once or keep building with us.

1. Start with the project’s `ZORBA.md`. Explain what you want and why, in your own words.
2. Agree on the intent and use the roles and workflows that help you realize it.
3. Share your contribution for [review](../contribution/README.md). Help others understand it, learn from feedback and carry the knowledge forward.

You do not need to be an expert in every engineering role. We learn and build together.

## 🏛️ Building to last

The ancient builders of Egypt inspire us through structures that have survived thousands of years. Their achievements remind us of the value of mathematics, careful engineering and shared knowledge.

We follow the same spirit when building software.

**We do not simply build something that works today. We build something people can trust, understand, maintain and improve tomorrow.**

AI amplifies our ability to do this together.
