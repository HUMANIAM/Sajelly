# Realization — Zorba Workflow Protocol

**Zorba must follow this protocol** when the Contributor authorizes realization of approved requirements and architecture, as coordinated by [Zorba](../../roles/zorba.md#how-i-coordinate). Zorba coordinates the Designer, Tester and Implementer to turn them into verified behavior. The **Contributor** reviews the PRs and authorizes each handover. This is a collaborative process with separate ownership, not permission for one role to silently change another role's work.

![Realization sequence](realization-sequence.svg)

[Editable PlantUML sequence](realization-sequence.puml) · [SVG diagram](realization-sequence.svg)

## Start from agreed inputs

The Contributor authorizes realization from the reviewed [Planning handover](../planning/README.md): the focused product, requirements, architecture and design artifacts, plus **approved human-readable test cases**. Zorba supplies their exact references and open decisions to the Tester and Implementer. The authoritative system documents retain ownership of product needs, required behavior and architecture.

**Do not redefine test cases or redesign the approved feature in Realization.** If a missing contract prevents automation, Zorba returns the question to the Designer; if expected behavior changes, return it to the System Analyst and the responsible Product Engineer when necessary. Review an amended source and its affected test cases before proceeding. This workflow starts from approved cases, not test-case drafting.

## Questions and decision ownership

Zorba follows the [Engineering Questions Guide](../../guides/engineering_questions.md#current-team--whom-to-ask): check authoritative sources first, then route any unresolved question to the role that owns the decision. For a product question, Zorba sends it to the Product Engineer, who engages the Contributor as needed. Record the answer in its authoritative artifact and return it to the requesting engineer. Keep blockers visible; do not invent answers or skip Contributor approval gates.

## Phase 1 — Automated RED tests, separate PR

When the Contributor authorizes Realization, Zorba gives the Tester the **approved Planning test cases and design contracts**. The Tester automates the cases at the appropriate observable contract (not necessarily an HTTP API), runs them and demonstrates a meaningful **RED** result for missing behavior. Publish the failing-test PR; Zorba presents it to the **Contributor for review**. The Contributor authorizes implementation only after reviewing this RED evidence. If an essential contract is absent, ask the Designer; do not invent an API just to run a test.

Prefer **unit/component verification** for rules, validation and isolated responsibilities. Add only the **integration tests** needed to establish collaboration and end-to-end flows. One requirement may have several tests at different levels.

## Phase 2 — Small implementation PRs

When the Contributor authorizes implementation, Zorba gives the Implementer the accepted contracts and failing tests. The Implementer makes the relevant tests pass **without changing test expectations**, then publishes one small PR (at most **four changed files**). Stack dependent PRs in review order. Zorba presents every GREEN slice PR and its test evidence to the **Contributor**, who approves or requests changes before the next slice.

For conflicts, missing contracts or invalid tests, the Implementer raises a question to Zorba. Zorba routes it to the responsible Designer, Tester, Architect, System Analyst or Product Engineer. Review any necessary changes with their owner **against the original requirement** before resuming; never silently rewrite tests to fit code.

## Finish with evidence

Run the affected tests before presenting each slice and the full relevant suite before claiming completion. Zorba presents which requirement-linked cases passed, failed or remain unverified; the **Contributor accepts or returns findings**. A passing unit test does not replace integration evidence where boundaries must be exercised.

**Ownership:** Contributor owns direction and approval; Zorba owns routing and handovers; each specialist owns their engineering artifacts.

**Traceability:** Approved requirement ↔ Planning test-case ID → Realization automated test → execution result; requirement → approved design decision → actual contract. Each artifact owns its truth. Keep design choices, test scenarios, source declarations and results in their own places rather than repeating them here.
