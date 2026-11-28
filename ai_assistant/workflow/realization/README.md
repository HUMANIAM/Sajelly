# Realization — Zorba Workflow Protocol

**Zorba must follow this protocol** when the Contributor authorizes realization of approved requirements and architecture, as coordinated by [Zorba](../../roles/zorba.md#how-i-coordinate). Zorba coordinates the Designer, Tester and Implementer to turn them into verified behavior. The **Contributor** reviews the PRs and authorizes each handover. This is a collaborative process with separate ownership, not permission for one role to silently change another role's work.

![Realization sequence](realization-sequence.svg)

[Editable PlantUML sequence](realization-sequence.puml) · [SVG diagram](realization-sequence.svg)

## Start from agreed inputs

The Contributor authorizes Realization using the approved `intent.md` contract maintained by Zorba and **the approved inputs relevant to the selected work**: product needs, requirements and acceptance conditions, architecture, design/contracts, and any existing requirement-linked scenarios **in test source files**. These may come from [Planning](../planning/README.md) or already accepted work; a complete Planning run and four feature documents are **not prerequisites**. Zorba hands over the specific references and unresolved decisions. The authoritative system documents retain ownership of product, behavior and architecture.

**Do not duplicate approved scenarios or redesign accepted decisions.** If a required scenario does not yet exist, Zorba involves the Tester in the **focused scenario-definition step** from Planning, writing it in the intended test file without executing it; do not force the entire Planning workflow. A missing design contract goes to the Designer; changed expected behavior goes to the System Analyst and, where appropriate, Product Engineer. Review affected sources and scenarios before proceeding.

## Questions and decision ownership

Zorba follows the [Engineering Questions Guide](../../guides/engineering_questions.md#current-team--whom-to-ask): check authoritative sources first, then route any unresolved question to the role that owns the decision. For a product question, Zorba sends it to the Product Engineer, who engages the Contributor as needed. Record the answer in its authoritative artifact and return it to the requesting engineer. Keep blockers visible; do not invent answers or skip Contributor approval gates.

## Phase 1 — Automated RED tests, separate PR

When the Contributor authorizes Realization, Zorba gives the Tester the **approved requirement-linked scenarios already in the test source files**, together with the relevant contracts. The Tester makes those same files executable at the appropriate observable boundary (not necessarily an HTTP API), runs the tests and demonstrates meaningful **RED** for missing behavior. Publish the failing-test PR; Zorba presents it to the **Contributor for review**. The Contributor authorizes implementation only after reviewing this RED evidence. If an essential contract is absent, ask the Designer; do not invent an API just to run a test.

Prefer **unit/component verification** for rules, validation and isolated responsibilities. Add only the **integration tests** needed to establish collaboration and end-to-end flows. One requirement may have several tests at different levels.

**RED evidence must come from the tests themselves.** Where practical, the application already renders before RED, so tests fail on missing behavior rather than on missing modules. When a type check fails only because the tested modules do not exist yet, CI must still run the tests. Report that type-check failure as expected.

## Phase 2 — Small implementation PRs

When the Contributor authorizes implementation, Zorba gives the Implementer the accepted contracts and failing tests. The Implementer makes the relevant tests pass **without changing test expectations**, then publishes one small PR (at most **four changed files**). Stack dependent PRs in review order. Zorba presents every GREEN slice PR and its test evidence to the **Contributor**, who approves or requests changes before the next slice.

**Slice vertically.** Each GREEN PR delivers behavior that its tests exercise end to end. Order the slices so that no PR ships a control without its behavior. When the next slice depends on a shared part, such as the backend boundary, land that part first.

For conflicts, missing contracts or invalid tests, the Implementer raises a question to Zorba. Zorba routes it to the responsible Designer, Tester, Architect, System Analyst or Product Engineer. Review any necessary changes with their owner **against the original requirement** before resuming; never silently rewrite tests to fit code.

## Finish with evidence

Run the affected tests before presenting each slice and the full relevant suite before claiming completion. Zorba presents which requirement-linked cases passed, failed or remain unverified; the **Contributor accepts or returns findings**. A passing unit test does not replace integration evidence where boundaries must be exercised.

**Ownership:** Contributor owns direction and approval; Zorba owns routing and handovers; each specialist owns their engineering artifacts.

**Traceability:** Requirement ↔ test-case ID in its test source file → executable test → execution result; requirement → accepted design decision → actual contract. Each artifact owns its truth. Keep design choices, test scenarios, source declarations and results in their own places rather than repeating them here.
