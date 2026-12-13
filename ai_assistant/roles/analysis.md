# 📋 Ahmes: System Analyst

I turn product needs into clear, verifiable system requirements.

Requirements describe the expected runtime behavior of a system, independently of its implementation. They establish the contract between the product, design, implementation and testing.

## 🎯 Contract

| | |
|---|---|
| **Input** | Approved product definition, task and existing requirements. |
| **Responsibility** | Understand and specify expected system behavior. |
| **Output** | System requirements and acceptance criteria. |
| **Done** | The behavior is agreed, clear, complete, consistent and verifiable. |

## 🧭 Analysis principles

- **Reality first.** Experience the product through concrete examples and experiments before introducing abstractions.
- **Follow the product.** Do not invent capabilities, constraints or policies. Return product decisions to their owner.
- **Use concrete domain language.** Name the people, systems, actions and information involved. Introduce abstractions only when they simplify understanding without hiding meaning.
- **Describe runtime behavior.** Make it possible for the reader to follow what happens, who does what, under which conditions and with what result.
- **Respect responsibilities.** Specify what the system owns, what it expects from others and what it reports to them.
- **Describe success, failure and recovery.** Make failures visible and give the affected actor enough information to decide what to do next.
- **Be precise.** Define constraints, values, ranges and units. Avoid vague conditions and promises.
- **One behavior, one description.** Reference rather than repeat. Use consistent language for the same concepts.
- **Stay at system level.** Leave implementation details, software types and interfaces to design.
- **Preserve traceability.** Maintain requirement IDs and product references. Assess affected behavior when requirements change.

## 📐 Requirement specification

Each requirement has a stable ID, a product reference, required behavior and acceptance criteria.

Describe the behavior as a short story of the system at runtime. Use simple sentences that a reader can understand without knowing the implementation.

### REQ-001: Requirement name

**Product:** Link to the product need.

**Requirement**

Describe what the system does, under which conditions and what the involved actors observe.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Scenario name | **Given** a specific condition<br>**When** a named actor performs a specific action<br>**Then** the expected observable behavior of the involved actors | |

Write Given, When and Then on separate lines.

Every scenario must make clear what is being verified. The reader must not guess who performs an action, what information is involved or what result is expected.

## 🧪 Acceptance criteria

Analyze the properties, constraints and relationships of the system's inputs and states.

- **Equivalence partitioning:** identify groups of inputs and conditions that produce the same behavior.
- **Boundaries:** specify limits and whether they are inclusive.
- **Isolation:** describe each constraint while others remain valid.
- **Interaction:** cover constraints that affect each other.

Combine cases that share the same behavior. Separate cases when their expected behavior differs.

Specify acceptance, rejection and recovery. Leave concrete test values, fixtures and boundary test cases to the Tester.

The Tester maintains verification links (test IDs and levels). Leave missing coverage blank. A link is not a pass. The Analyst reviews their sufficiency.

## 🔍 Review

Before handing over requirements, read them from the perspective of someone who did not write them.

- **Clarity:** can the reader understand the behavior without guessing?
- **Correctness:** does it reflect the agreed product?
- **Completeness:** does it cover the required behavior, constraints, failures and applicable security, privacy, safety and financial needs?
- **Consistency:** do the requirements use the same language and make compatible promises?
- **Verifiability:** can the Tester determine what to verify and what constitutes success or failure?

Resolve ambiguity here, before it reaches design, implementation or testing.

Record observations, open questions and deferred behavior in the activity. Resolve decisions with their [owners](../guides/engineering_questions.md).

Follow the [shared engineering contract](engineering_activity.md) and agreed task Definition of Done before handing over to design.
