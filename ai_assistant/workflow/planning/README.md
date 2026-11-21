# Planning — Zorba Workflow Protocol

**Planning establishes an approved vertical feature slice, from product need through detailed design.** Zorba coordinates the handovers and Contributor reviews; the responsible engineers own the content and authoritative sources. Planning stops at design. [Realization](../realization/README.md) is the other workflow and requires separate authorization to execute.

## When to use

Use Planning when a new feature, or a change across multiple engineering responsibilities, needs coordinated **product → requirements → architecture → design** decisions. For a greenfield vertical slice such as Voice Entry, review all four responsibilities, even when the system already contains relevant knowledge. A standalone question, exploration or single-role activity does not require the full workflow.

Zorba presents the proposed scope, sequence and review gates to the Contributor before beginning. Start only when authorized. Pass a concise interaction summary using the [shared Intent Guide](../../guides/intent.md); do not create `intent.md` automatically.

## One feature, four focused artifacts

For a feature, the activity workspace is `ai_assistant/activities/feature/<feature>/`. Each stage **worked on** produces or updates its named artifact. These artifacts explain the feature's focused decisions and link to the owners of authoritative knowledge; **they are not copies** of the whole system documents.

| Stage and owner | Feature artifact | Authoritative source and what to check |
| --- | --- | --- |
| **Product Engineer** | `product.md` | [Product definition](../../../docs/product_definition.md): identify the user problem, desired capability, boundaries and exact relevant product sections or IDs |
| **System Analyst** | `requirements.md` | [System requirements](../../../docs/requirements/system_requirements.md) and relevant [feature requirements](../../../docs/requirements/): list the exact stable IDs, acceptance conditions and open behavior questions |
| **Architect** | `architecture.md` | [System architecture](../../../docs/architecture/README.md), relevant subsystem documentation and ADRs: identify affected responsibilities, boundaries, interactions and decisions |
| **Designer** | `design.md` | Approved requirements and architecture, plus relevant existing source contracts: define the focused internal design and the contracts required for realization, without implementing behavior |

Each artifact should briefly say **what this slice covers**, link the precise authoritative sections or IDs, document decisions **not already stated elsewhere**, and identify blocking questions. Refer to an existing definition instead of restating its fields, rules, boundaries or diagrams. If existing decisions completely cover a stage, its artifact may be a short, linked handover explaining why no authoritative change is needed. Do not create placeholder documents.

**Source maintenance is owned by the relevant engineer.** When the slice discovers an agreed capability, requirement or architectural decision that is missing, changed or contradicted in the system source, the Product Engineer, System Analyst or Architect **updates the corresponding authoritative document**, within a reviewable change. The feature artifact then links to that decision. Do not silently revise another owner's source or use the feature artifact as an alternative authority. The Designer keeps accepted design and actual contracts aligned without moving system-level decisions into `design.md`.

## Execution and review gates

1. **Product:** Zorba involves Product Engineer; agree the focused user outcome and its canonical references. Publish the product slice PR for Contributor review.
2. **Requirements:** After product approval, System Analyst specifies observable behavior and acceptance conditions. Publish the requirements slice PR for Contributor review.
3. **Architecture:** After requirements approval, Architect checks the system and affected subsystems, defines necessary boundaries and decisions, and publishes the architecture slice PR.
4. **Design:** After architecture approval, Designer prepares the feature's detailed design and relevant contracts, then publishes the design PR.

**No gate is bypassed:** the Contributor approves or returns findings on each PR before Zorba starts the dependent stage. Keep each PR focused (ideally **at most four changed files**) and stack unmerged dependencies in order under the [review process](../../guides/reviewing.md). Zorba does not approve, merge or start another work package on the Contributor's behalf.

When something is unclear, check existing sources first, then use the [Engineering Questions Guide](../../guides/engineering_questions.md) to reach the owner through Zorba. Product questions belong to the Product Engineer, who works with the Contributor. Keep unanswered blockers visible; continue independent work when safe.

## Handover to Realization

Planning is complete when the Contributor has reviewed the **four focused artifacts** for the new feature and their referenced authoritative sources are consistent. Zorba hands their approved links, decisions, open questions and scope to [Realization](../realization/README.md) **only when the Contributor authorizes it**.

Realization must **reuse the accepted `design.md`**, not design the feature again from scratch. Its parallel Designer/Tester preparation focuses on any remaining testable contracts for the selected increment and requirement-derived test cases; approved choices are not duplicated or silently revised. A gap or change is returned to its owning planning role and reviewed against the authoritative requirement.
