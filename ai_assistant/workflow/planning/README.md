# Planning — Zorba Workflow Protocol

**Planning establishes an approved vertical feature slice, from product need through detailed design and human-readable test cases.** Zorba coordinates the handovers and Contributor reviews; engineers own their artifacts and the authoritative sources. Planning **stops before executable tests and implementation**. [Realization](../realization/README.md) is the second workflow and needs separate authorization.

## When to use

Use Planning when a new feature or cross-responsibility change needs coordinated **product → requirements → architecture → design → test-case definition**. For a new vertical slice such as Voice Entry, involve all five responsibilities even when the system already contains relevant knowledge. A question, exploration or single-role activity does not automatically need this workflow.

Zorba presents the proposed scope, sequence and review gates to the Contributor. Start only when authorized. Pass a concise interaction summary using the [shared Intent Guide](../../guides/intent.md); do not create `intent.md` by default.

## One feature, focused artifacts

For a feature, Product, Requirements, Architecture and Design artifacts belong in `ai_assistant/activities/feature/<feature>/`. The Tester's scenario artifact belongs in `ai_assistant/activities/test/<feature>/`. Each worked stage creates or updates **one focused reviewable artifact**, using links to the authoritative system sources rather than copying them.

| Stage and owner | Focused artifact | Authoritative source and responsibility |
| --- | --- | --- |
| **Product Engineer** | `product.md` | [Product definition](../../../docs/product_definition.md): identify the user problem, expected capability, scope and exact relevant sections or product IDs |
| **System Analyst** | `requirements.md` | [System requirements](../../../docs/requirements/system_requirements.md) and relevant [requirement sections](../../../docs/requirements/): reference stable IDs, observable behavior and acceptance conditions |
| **Architect** | `architecture.md` | [System architecture](../../../docs/architecture/README.md), affected subsystem architecture and ADRs: identify responsibilities, boundaries, interactions and decisions |
| **Designer** | `design.md` | Approved requirements and architecture plus source contracts: define the focused internal design and interfaces without behavior implementation |
| **Tester** | `test_cases.md` | Approved requirements and their acceptance conditions, informed by design: define **named, human-readable Given / When / Then scenarios** with unique test IDs and requirement links |

Each artifact briefly states **what this slice covers**, links the specific authoritative sections or IDs, records decisions **not already defined elsewhere**, and identifies blocking questions. If existing sources already cover a stage, its artifact can be a short linked handover explaining that no authoritative change is needed. Avoid placeholder documents and duplicated requirements, schemas, boundaries or diagrams.

**Source maintenance is owned by the relevant engineer.** When an agreed capability, requirement or architectural decision is absent, changed or contradicted in a system-level source, the Product Engineer, System Analyst or Architect updates **their authoritative document** through review. The feature artifact references the updated source rather than becoming a competing source of truth. The Designer maintains consistency with accepted architecture and actual contracts. The Tester returns unclear or untestable behavior to its requirement owner; it does not invent expected behavior.

## Execution and review gates

1. **Product:** Product Engineer establishes the focused user outcome and canonical references. Present the product slice PR to the Contributor for review.
2. **Requirements:** After product approval, System Analyst defines testable behavior and acceptance conditions. Present a requirements PR for review.
3. **Architecture:** After requirements approval, Architect checks the affected system/subsystem boundaries and decisions. Present the architecture PR for review.
4. **Design:** After architecture approval, Designer prepares the detailed design and necessary contracts. Present the design PR for review.
5. **Test cases, no code:** After design approval, Tester derives scenarios **from the approved requirements**, using the design only to understand relevant boundaries. Give each scenario a stable ID, clear title, requirement reference, and **Given / When / Then** steps with observable expected outcomes. Cover meaningful success, failure and boundary cases. Link requirements and case IDs in both directions where the authoritative sources support this. **No automated tests, implementation code, dependencies, fixtures, mocks or API calls in this stage.** Present a separate test-case PR for Contributor review.

**Every review is a handover gate.** The Contributor approves or requests corrections before Zorba moves to the dependent stage. Keep PRs small and focused (normally at most four changed files), stacking unmerged dependencies in review order under the [review process](../../guides/reviewing.md). Zorba does not approve, merge or start the next work package on the Contributor's behalf.

For unclear information, check existing sources first, then follow the [Engineering Questions Guide](../../guides/engineering_questions.md) through Zorba. Product questions belong to the Product Engineer, who works with the Contributor. Keep blockers visible while continuing independent work when safe.

## Handover to Realization

Planning is complete when the Contributor has reviewed the **four feature artifacts and the separate human-readable test-case artifact**, and their referenced authoritative sources are consistent. The output is an approved design **and a shared agreement on expected behavior**, not running software.

With separate Contributor authorization, Zorba hands the accepted product, requirements, architecture, design and test-case references to [Realization](../realization/README.md). **Tester first automates the approved cases to demonstrate RED; Implementer then writes behavior to make them GREEN.** Realization reuses approved design and expectations; any discovered gap or proposed change returns to its owning role for review rather than silently redefining them.
