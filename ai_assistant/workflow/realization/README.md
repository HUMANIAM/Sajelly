# Realization — Zorba Workflow Protocol

**Zorba must follow this protocol** when the Contributor authorizes realization of approved requirements and architecture, as coordinated by [Zorba](../../roles/zorba.md#how-i-coordinate). Zorba coordinates the Designer, Tester and Implementer to turn them into verified behavior. The **Contributor** reviews the PRs and authorizes each handover. This is a collaborative process with separate ownership, not permission for one role to silently change another role's work.

[Realization sequence (PlantUML)](realization-sequence.puml)

## Start from agreed inputs

The Contributor authorizes Realization using the approved `intent.md` contract maintained by Zorba and **the approved inputs relevant to the selected work**: product needs, requirements and acceptance conditions, architecture, design/contracts, and any existing requirement-linked scenarios **in test source files**. These may come from [Planning](../planning/README.md) or already accepted work; a complete Planning run and four feature documents are **not prerequisites**. Zorba hands over the specific references and unresolved decisions. The authoritative system documents retain ownership of product, behavior and architecture.

**Do not duplicate approved scenarios or redesign accepted decisions.** A missing design contract goes to the Designer; changed expected behavior goes to the System Analyst and, where appropriate, Product Engineer. Review affected sources and scenarios before proceeding.

## Independent paths, then integration

The **backend** and the **frontend** are realized on **independent paths**. Each path follows the design PR and the capability PRs below against the **agreed contract** between them. The Designer defines that contract in the first design PR that needs it, with the Contributor's agreement; the other path references it. The frontend verifies against a mock of that contract and does not wait for the backend.

When both paths are GREEN, an **integration PR** connects them. It is realized like a capability, in the same four commits: the Tester adds end-to-end tests against the real backend and shows RED; the Implementer replaces the mock and makes them GREEN; the Tester writes its verification report. A contract mismatch found during integration goes back to the Designer, or to the Architect if it changes the subsystem boundary. Neither path silently adapts to the other.

Frontend artifacts in the activity folder start with `frontend-` ([Documentation Guide](../../guides/documentation.md#name-frontend-activity-artifacts)).

## Questions and decision ownership

Zorba follows the [Engineering Questions Guide](../../guides/engineering_questions.md#current-team--whom-to-ask): check authoritative sources first, then route any unresolved question to the role that owns the decision. For a product question, Zorba sends it to the Product Engineer, who engages the Contributor as needed. Record the answer in its authoritative artifact and return it to the requesting engineer. Keep blockers visible; do not invent answers or skip Contributor approval gates.

## PR 1 — Low-level design, documents only (Designer)

When no approved design covers the path yet, the Designer publishes one. An existing approved design needs no PR. The design is **documents only**, reviewed, approved and merged before any code:

- **Diagrams:** PlantUML class, state or sequence diagrams where they clarify behavior.
- **Physical structure:** the folders and files, with each one's responsibility, listed by path.
- **Contracts:** interfaces between components and with the other path, including the agreed backend contract.
- **Decisions:** an ADR for each significant one.

The contracts become code one capability at a time, in each capability's realization PR. The Contributor reviews and merges the design before any capability is realized against it ([Designer's handover](../../roles/design.md#handover)).

## Realization: one capability per PR

The design is realized **one capability at a time**, each in its own small PR, stacked in the order the capabilities build on each other. For the speech-entry backend, that is the recording rules, then the audio model, the voice interaction store, the HTTP contract and the service, and then the levels that join them: component, integration and system.

A capability PR carries **only what its capability needs**: its production API, its tests and their test infrastructure, its requirement changes and links, its implementation and its report. Nothing in it waits for a later capability, so its CI passes on its own, coverage included. A change that would serve several capabilities lands with the first one that uses it.

Every capability PR has **four commits, in this order**, so the reviewer can follow the capability from its API to its evidence.

### 1. Production API (Designer)

The modules and classes the capability adds or changes, with [documented contracts](../../guides/documentation.md#document-code-as-a-contract) and no behavior: every body raises `NotImplementedError`. A change it forces elsewhere, such as an import in a module that a later capability replaces, is mechanical fallout; the commit and the file comment say so. Skip this commit when the capability adds or changes no API.

### 2. RED: tests linked to requirements (Tester)

The Tester turns the approved scenarios into executable tests at the appropriate observable boundary (not necessarily an HTTP API). If a needed scenario does not exist yet, the Tester writes it in the intended test file in this commit. Tests are **linked to requirements in both directions**:

- **Test → requirement:** each test carries its test-case ID and requirement IDs ([test metadata](../../roles/testing.md#test-case-format)).
- **Requirement → test:** each covered acceptance criterion in its owning requirement file under [`docs/requirements/`](../../../docs/requirements/) lists its test cases in the Verification column of its table, each linked to its test file. The Tester changes only that column; the System Analyst reviews the change.

Prefer **unit/component verification** for rules, validation and isolated responsibilities. Add only the **integration tests** needed to establish collaboration and end-to-end flows. One requirement may have several tests at different levels. If an essential contract is absent, ask the Designer; do not invent an API just to run a test.

**RED evidence must come from the tests themselves:** they fail on the missing behavior, never on a test or its infrastructure. Push the RED commit on its own, so CI records its run; that run is the RED evidence.

### 3. GREEN: the minimal implementation (Implementer)

The [Implementer](../../roles/implementation.md) makes the RED tests pass with **the minimal behavior they ask for**, **without changing test expectations** or the documented contracts. For conflicts, missing contracts or invalid tests, the Implementer raises a question to Zorba, who routes it to the responsible owner. Review any change with that owner **against the original requirement** before resuming; never silently rewrite tests to fit code. It never ships a control without its behavior: everything the commit adds, its tests exercise.

### 4. Verification report (Tester)

The **Tester writes the capability's verification report** as `verification-report/<capability>.md` in the activity folder (`frontend-verification-report/<capability>.md` on the frontend path). It is shared communication between the Implementer and the Tester. Base its CI evidence on the [CI verification report template](../../guides/ci_verification_report.md) and include:

- Requirement → acceptance criterion → test-case ID → level → what it verifies → RED and GREEN results (✅ passed, ❌ failed, ⏳ pending, ⏭️ not run with a reason). The **RED column references the RED commit** and its CI run; the **GREEN column references the GREEN commit** and its CI run.
- The acceptance criteria this capability leaves unverified, and where they will be verified.

## Finish with evidence

Run the affected tests before presenting the PR and the full relevant suite before claiming completion. Zorba presents the verification report; the **Contributor accepts or returns findings**. A passing unit test does not replace integration evidence where boundaries must be exercised.

**PR size:** see [one phase per review](../../guides/README.md#one-phase-per-review).

**Ownership:** Contributor owns direction and approval; Zorba owns routing and handovers; each specialist owns their engineering artifacts.

**Traceability:** Requirement ↔ test-case ID (in the test file and in the requirement) → executable test → result in the verification report; requirement → accepted design decision → actual contract. Each artifact owns its truth. Keep design choices, test scenarios, source declarations and results in their own places rather than repeating them here.
