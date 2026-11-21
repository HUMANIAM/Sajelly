# Realization — Zorba Workflow Protocol

**Zorba must follow this protocol** when the Contributor authorizes realization of approved requirements and architecture, as coordinated by [Zorba](../../roles/zorba.md#how-i-coordinate). Zorba coordinates the Designer, Tester and Implementer to turn them into verified behavior. The **Contributor** reviews the PRs and authorizes each handover. This is a collaborative process with separate ownership, not permission for one role to silently change another role's work.

![Realization sequence](realization-sequence.svg)

[Editable PlantUML sequence](realization-sequence.puml) · [SVG diagram](realization-sequence.svg)

## Start from agreed inputs

The Contributor authorizes realization from the current intent, product goal, approved system requirements **and acceptance criteria**, relevant architecture and any [approved Planning handover](../planning/README.md). Zorba provides these focused inputs to both Designer and Tester. Reuse an approved feature `design.md` and its decisions; the Designer prepares or refines only the contracts still needed for this realization slice rather than rewriting accepted design. These authoritative inputs settle disagreements; questions go to the role that owns the answer. Product questions reach the Contributor through the Product Engineer; specialists never bypass Zorba's routing.

## Questions and decision ownership

Zorba follows the [Engineering Questions Guide](../../guides/engineering_questions.md#current-team--whom-to-ask): check authoritative sources first, then route any unresolved question to the role that owns the decision. For a product question, Zorba sends it to the Product Engineer, who engages the Contributor as needed. Record the answer in its authoritative artifact and return it to the requesting engineer. Keep blockers visible; do not invent answers or skip Contributor approval gates.

## Phase 1 — Parallel preparation, separate PRs

- **Designer:** Define the **physical structure first**, then the logical responsibilities and contracts (types, signatures, inputs/outputs, preconditions, postconditions, invariants, validation, relevant errors). Deliver a design PR. No behavior implementation. Link exact requirements and declarations instead of copying definitions.
- **Tester:** Independently turn acceptance criteria into named, stable-ID **Given / When / Then** test cases. Link requirement IDs to test-case IDs **in both directions**, organize cases by responsibility and test level, and publish a test-case PR. This stage needs **no implementation, API calls, imports, fixtures or external dependencies**. Use basic language types only if helpful; fixtures emerge later when justified. Keep test-case changes in the testing workspace; route required changes to authoritative requirements through their owner.
- **Zorba → Contributor:** Present **each PR as soon as it is ready**, regardless of which finishes first. The Contributor reviews it, approves or requests changes, and Zorba routes feedback to the owner. The two reviews are independent; **both must be approved** before automation begins.

## Phase 2 — Automated RED tests, separate PR

After reviewing both preparation PRs, the **Contributor asks Zorba to start test automation**. Zorba gives the Tester the **reviewed cases and approved design contracts**. The Tester automates the cases at the appropriate observable contract (not necessarily an HTTP API), runs them and demonstrates a meaningful **RED** result for missing behavior. Publish the failing-test PR; Zorba presents it to the **Contributor for review**. The Contributor authorizes implementation only after reviewing this RED evidence. If an essential contract is absent, ask the Designer; do not invent an API just to run a test.

Prefer **unit/component verification** for rules, validation and isolated responsibilities. Add only the **integration tests** needed to establish collaboration and end-to-end flows. One requirement may have several tests at different levels.

## Phase 3 — Small implementation PRs

When the Contributor authorizes implementation, Zorba gives the Implementer the accepted contracts and failing tests. The Implementer makes the relevant tests pass **without changing test expectations**, then publishes one small PR (at most **four changed files**). Stack dependent PRs in review order. Zorba presents every GREEN slice PR and its test evidence to the **Contributor**, who approves or requests changes before the next slice.

For conflicts, missing contracts or invalid tests, the Implementer raises a question to Zorba. Zorba routes it to the responsible Designer, Tester, Architect, System Analyst or Product Engineer. Review any necessary changes with their owner **against the original requirement** before resuming; never silently rewrite tests to fit code.

## Finish with evidence

Run the affected tests before presenting each slice and the full relevant suite before claiming completion. Zorba presents which requirement-linked cases passed, failed or remain unverified; the **Contributor accepts or returns findings**. A passing unit test does not replace integration evidence where boundaries must be exercised.

**Ownership:** Contributor owns direction and approval; Zorba owns routing and handovers; each specialist owns their engineering artifacts.

**Traceability:** Requirement ↔ test-case ID → automated test → execution result; requirement → design decision → actual contract. Each artifact owns its truth. Keep design choices, test scenarios, source declarations and results in their own places rather than repeating them here.
