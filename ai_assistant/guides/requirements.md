# Requirements Engineering

This is the authoritative shared engineering knowledge for specifying and assessing system requirements. It applies equally to the System Analyst's work, the author's self-review and independent review. It does not assign an author or reviewer or define the review workflow.

## Quality of the requirements contract

| Criterion | Engineering standard |
| --- | --- |
| Correctness | Each promise reflects approved product intent, including applicable functional and non-functional behavior. |
| Completeness | Cover relevant inputs, states, properties, constraints, success, failure and recovery, including applicable security, authentication, authorization, privacy, financial correctness, safety and robustness. Identify missing promises, not merely defects in written text. |
| Consistency | Related requirements and acceptance conditions agree in behavior, units, terminology, limits and ownership. |
| Verifiability | Observable inputs, conditions and outcomes, with measurable limits where applicable, enable objective assessment without choosing an implementation. |

## Authoritative requirements structure

Start at [`docs/requirements/system_requirements.md`](../../docs/requirements/system_requirements.md). It is an **index**. Each system requirement has exactly one authoritative definition in the relevant topic document under `docs/requirements/`:

- [`voice_interaction.md`](../../docs/requirements/voice_interaction.md) — `VOICE-...` recording, spoken feedback, corrections and recovery.
- [`drafts.md`](../../docs/requirements/drafts.md) — `DRAFT-...` review, confirmation, persistence and draft lifecycle.
- [`customers.md`](../../docs/requirements/customers.md) — `CUST-...` customer information and identity.
- [`sales.md`](../../docs/requirements/sales.md) — `SALE-...` payments and financial rules.
- [`access.md`](../../docs/requirements/access.md) — `ACCESS-...` access and permissions.

Before editing, read the approved [product definition](../../docs/product_definition.md), the slice's approved product scope and these existing requirements. **Update the owning definition rather than restating or copying its rules** in a new document, a slice, or another feature's requirements. Reference stable IDs across boundaries. Preserve IDs and avoid silently redefining broader requirements to suit one demonstration. When a slice exercises only part of a broader requirement, identify that coverage and its deferred behavior explicitly in the activity's analysis, not in the requirement text.

## Requirement format

For each affected requirement, write or revise its existing authoritative definition in the owning file. Do not make a duplicate standalone system requirements document.

Each requirement contains:

- **Requirement ID:** Stable, unique identifier.
- **Product reference:** Link to the product need.
- **Required behavior:** What Sajelly must do.
- **Acceptance conditions:** a table per requirement with the columns **Scenario** (a short name), **Given / When / Then** and **Verification**, written as [below](#acceptance-conditions-equivalence-partitioning-and-boundary-values). Verification links the relevant verification evidence or test cases and their level, or shows — while coverage is missing. A planned test or a link to a test is not evidence that the system passed.

Include constraints and open questions when relevant. Identify which unanswered questions block further work.

### Acceptance conditions: equivalence partitioning and boundary values

Acceptance conditions define when the system's behavior is acceptable. If the system satisfies every stated acceptance condition, there must be sufficient grounds to accept the relevant behavior for its intended use. Each condition must be objectively verifiable by testing, inspection, analysis or demonstration, as appropriate. Equivalence partitioning and boundary value analysis are techniques for establishing completeness, not objectives in themselves:

1. **Name the properties the outcome depends on.** A recording, for example, has a format, encoded size, captured duration and decodable audio.
2. **Partition each property** into the values the requirement accepts and the values it rejects. Give the property a symmetric pair of scenarios, named in the same words, such as **Supported format accepted** and **Unsupported format rejected**.
3. **Vary one property per scenario.** Keep other properties valid to isolate the outcome. Define shared preconditions once where they apply; do not repeat constraints in every row. If an invalid input makes another property unassessable (such as an empty recording with no duration), do not require that property to be established for rejection. Specify combinations of invalid inputs or interacting constraints separately when their behavior matters.
4. **Place every input with the property it violates.** An empty recording violates the size, not the format.
5. **Name the boundaries.** Where a partition has edges, state their units, measurement resolution and inclusivity. Specify the expected outcomes immediately below, at and above each applicable boundary. For example, at an inclusive upper byte limit N, N - 1 and N are accepted if otherwise valid, and N + 1 is rejected; a lower bound of 1 byte separately rejects 0. The Tester derives tests from these conditions.
6. **State the Then as the user observes it.** Each rejection says what the user is told, so its explanation is part of the contract.

Preserve existing requirement IDs and their meaning. New features receive their own sections and IDs.

Requirements describe behavior, not software design. State what Sajelly does, such as "a missing detail is shown as «غير محدد»", rather than what a slice leaves out; the analysis records what is not covered.

## Change impact analysis

When a constraint or expected behavior changes, assess the whole affected contract, not just the changed lines. Revisit existing and new acceptance conditions, shared preconditions, related requirements and downstream verification references. For example, adding a duration limit affects scenarios for format, size and audio as well as duration. A scenario that promises acceptance must not inadvertently admit an otherwise invalid recording. Preserve existing behavior outside the agreed scope and raise contradictions with the responsible owner. Record material gaps rather than treating them as resolved.

## Acceptance and Definition of Done

Both the author and reviewer use the same agreed [activity contract](../roles/engineering_activity.md#activity-contract) and applicable [task acceptance criteria and Definition of Done](../../product-backlog/task_template.md). Task acceptance criteria specify what this particular contribution achieves; system acceptance conditions specify the system's behavior. Do not confuse the two or duplicate their authoritative definitions.

A requirements contribution is ready for independent review when:

- The agreed product need and task acceptance criteria are reflected accurately.
- The requirements meet the quality criteria and format above, with explicit relevant partitions, boundaries, failures and recovery.
- Change impact has been assessed across the affected contract, including unchanged conditions; IDs and traceability are maintained without duplicate definitions.
- Open questions, limitations and verification gaps are visible. Downstream engineering can proceed without guessing essential behavior or boundaries once blocking decisions are resolved.
- The author has assessed the actual changeset against the same standard used for independent review and recorded relevant evidence.

Completion of the task additionally requires its agreed Definition of Done and the applicable independent and contributor review gates. Self-review is not independent approval; a requirement's acceptance condition being specified is not proof of its realization.
