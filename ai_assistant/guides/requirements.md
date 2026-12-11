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

- [`voice_interaction.md`](../../docs/requirements/voice_interaction.md) — `VOICE-...` recording policy, interaction workflow, spoken feedback, corrections and recovery.
- [`audio_decoder.md`](../../docs/requirements/audio_decoder.md) — `AUDIO-...` audio decoding behavior, independent of recording acceptance policy.
- [`speech_model.md`](../../docs/requirements/speech_model.md) — `MODEL-...` speech understanding and generation.
- [`privacy.md`](../../docs/requirements/privacy.md) — `PRIVACY-...` agreement and external data processing.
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

Acceptance conditions specify observable behavior, not individual test cases.

- **Define the properties and constraints.** State supported values, permitted ranges, units and inclusivity once in the requirement.
- **Specify acceptance and rejection.** Describe the expected outcome for each property, assuming other constraints hold. Specify interacting constraints when their combined behavior matters. Include user-visible failure explanations and recovery.
- **Leave test design to the Tester.** Derive test cases using equivalence partitioning and boundary value analysis. Concrete test inputs, boundary offsets, fixtures and test configuration belong in tests, not requirements.
- **Keep verification links concise.** List test IDs with links and test levels. Do not repeat their scenarios or inputs.

Preserve existing requirement IDs and their meaning. New features receive their own sections and IDs.

Requirements describe behavior, not software design. State what Sajelly does, such as "a missing detail is shown as «غير محدد»", rather than what a slice leaves out; the analysis records what is not covered.

## Change impact analysis

When a constraint or expected behavior changes, assess the whole affected contract, not just the changed lines. Revisit existing and new acceptance conditions, shared preconditions, related requirements and downstream verification references. For example, adding a duration limit affects scenarios for format, size and audio as well as duration. A scenario that promises acceptance must not inadvertently admit an otherwise invalid recording. Preserve existing behavior outside the agreed scope and raise contradictions with the responsible owner. Record material gaps rather than treating them as resolved.

## Acceptance and Definition of Done

Both the author and reviewer use the same agreed [activity contract](../roles/engineering_activity.md#activity-contract) and applicable [task acceptance criteria and Definition of Done](../../product-backlog/task_template.md). Task acceptance criteria specify what this particular contribution achieves; system acceptance conditions specify the system's behavior. Do not confuse the two or duplicate their authoritative definitions.

A requirements contribution is ready for independent review when:

- The agreed product need and task acceptance criteria are reflected accurately.
- The requirements meet the quality criteria and format above, with clear constraints, observable acceptance and rejection, and relevant failures and recovery.
- Change impact has been assessed across the affected contract, including unchanged conditions; IDs and traceability are maintained without duplicate definitions.
- Open questions, limitations and verification gaps are visible. Downstream engineering can proceed without guessing essential behavior or boundaries once blocking decisions are resolved.
- The author has assessed the actual changeset against the same standard used for independent review and recorded relevant evidence.

Completion of the task additionally requires its agreed Definition of Done and the applicable independent and contributor review gates. Self-review is not independent approval; a requirement's acceptance condition being specified is not proof of its realization.
