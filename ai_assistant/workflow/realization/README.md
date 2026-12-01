# Realization — Zorba Workflow Protocol

**Zorba must follow this protocol** when the Contributor authorizes realization of approved requirements and architecture, as coordinated by [Zorba](../../roles/zorba.md#how-i-coordinate). Zorba coordinates the Designer, Tester and Implementer to turn them into verified behavior. The **Contributor** reviews the PRs and authorizes each handover. This is a collaborative process with separate ownership, not permission for one role to silently change another role's work.

[Realization sequence (PlantUML)](realization-sequence.puml)

## Start from agreed inputs

The Contributor authorizes Realization using the approved `intent.md` contract maintained by Zorba and **the approved inputs relevant to the selected work**: product needs, requirements and acceptance conditions, architecture, design/contracts, and any existing requirement-linked scenarios **in test source files**. These may come from [Planning](../planning/README.md) or already accepted work; a complete Planning run and four feature documents are **not prerequisites**. Zorba hands over the specific references and unresolved decisions. The authoritative system documents retain ownership of product, behavior and architecture.

**Do not duplicate approved scenarios or redesign accepted decisions.** A missing design contract goes to the Designer; changed expected behavior goes to the System Analyst and, where appropriate, Product Engineer. Review affected sources and scenarios before proceeding.

## Independent paths, then integration

The **backend** and the **frontend** are realized on **independent paths**. Each path follows the three PRs below against the **agreed contract** between them. The Designer defines that contract in the first design PR that needs it, with the Contributor's agreement; the other path references it. The frontend verifies against a mock of that contract and does not wait for the backend.

When both paths are GREEN, an **integration PR** connects them. It follows the same gates: the Tester adds end-to-end tests against the real backend and shows RED; the Implementer replaces the mock and makes them GREEN; the Tester updates the verification report. A contract mismatch found during integration goes back to the Designer, or to the Architect if it changes the subsystem boundary. Neither path silently adapts to the other.

Frontend artifacts in the activity folder start with `frontend-` ([Documentation Guide](../../guides/documentation.md#name-frontend-activity-artifacts)).

## Questions and decision ownership

Zorba follows the [Engineering Questions Guide](../../guides/engineering_questions.md#current-team--whom-to-ask): check authoritative sources first, then route any unresolved question to the role that owns the decision. For a product question, Zorba sends it to the Product Engineer, who engages the Contributor as needed. Record the answer in its authoritative artifact and return it to the requesting engineer. Keep blockers visible; do not invent answers or skip Contributor approval gates.

## PR 1 — Low-level design (Designer)

When no approved design covers the path yet, the Designer publishes one. An existing approved design needs no PR. The design contains:

- **Diagrams:** PlantUML class, state or sequence diagrams where they clarify behavior.
- **Physical structure:** the folders and files, with each one's responsibility.
- **Contracts:** interfaces between components and with the other path, including the agreed backend contract. Component contracts are written as code: the modules and classes of the physical structure, with [documented contracts](../../guides/documentation.md#document-code-as-a-contract) and no behavior.

The Designer publishes it as [two stacked PRs](../../roles/design.md#handover): the low-level design without code, then the physical and logical structure as documented code. The Contributor reviews the design before tests are written against it.

## PR 2 — RED tests linked to requirements (Tester)

The Tester turns the approved scenarios into executable tests at the appropriate observable boundary (not necessarily an HTTP API). If a needed scenario does not exist yet, the Tester writes it in the intended test file in this PR. Tests are **linked to requirements in both directions**:

- **Test → requirement:** each test carries its test-case ID and requirement IDs ([test metadata](../../roles/testing.md#test-case-format)).
- **Requirement → test:** each covered acceptance criterion in its owning requirement file under [`docs/requirements/`](../../../docs/requirements/) lists its test cases in the Verification column of its table, each linked to its test file. The Tester changes only that column; the System Analyst reviews the change.

The Tester runs the tests and demonstrates meaningful **RED** for the missing behavior. If an essential contract is absent, ask the Designer; do not invent an API just to run a test.

Prefer **unit/component verification** for rules, validation and isolated responsibilities. Add only the **integration tests** needed to establish collaboration and end-to-end flows. One requirement may have several tests at different levels.

**RED evidence must come from the tests themselves.** Where practical, the application already renders before RED, so tests fail on missing behavior rather than on missing modules. When a type check fails only because the tested modules do not exist yet, CI must still run the tests. Report that type-check failure as expected.

## PR 3 — Realization GREEN with verification report (Implementer and Tester)

The [Implementer](../../roles/implementation.md) makes the RED tests pass **without changing test expectations** or the documented contracts. For conflicts, missing contracts or invalid tests, the Implementer raises a question to Zorba, who routes it to the responsible owner. Review any change with that owner **against the original requirement** before resuming; never silently rewrite tests to fit code.

**Slice vertically.** The PR delivers behavior that its tests exercise end to end, and never ships a control without its behavior. When the realization is too large to review as one outcome, split it into stacked slices, each a coherent vertical outcome. When a later slice depends on a shared part, such as the backend boundary, land that part first.

Before the PR is presented, the **Tester generates the verification report** and adds it to the same PR as `verification-report.md` in the activity folder (`frontend-verification-report.md` on the frontend path). It is shared communication between the Implementer and the Tester. With stacked slices, each slice updates the same report and the last one completes it. Base its CI evidence on the [CI verification report template](../../guides/ci_verification_report.md) and include:

- Requirement → test-case ID → level → result (✅ passed, ❌ failed, ⏳ pending, ⏭️ not run with a reason).
- Requirements or acceptance criteria that remain unverified, and why.
- The CI run it reports on.

## Finish with evidence

Run the affected tests before presenting the PR and the full relevant suite before claiming completion. Zorba presents the verification report; the **Contributor accepts or returns findings**. A passing unit test does not replace integration evidence where boundaries must be exercised.

**PR size:** see [one phase per review](../../guides/README.md#one-phase-per-review).

**Ownership:** Contributor owns direction and approval; Zorba owns routing and handovers; each specialist owns their engineering artifacts.

**Traceability:** Requirement ↔ test-case ID (in the test file and in the requirement) → executable test → result in the verification report; requirement → accepted design decision → actual contract. Each artifact owns its truth. Keep design choices, test scenarios, source declarations and results in their own places rather than repeating them here.
