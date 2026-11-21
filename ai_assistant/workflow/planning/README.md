# Planning — Zorba Workflow Protocol

**Planning helps the Contributor establish what to build and how to verify it, using only the engineering responsibilities needed for the request.** The full path is **Product → Requirements → Architecture → Design → human-readable test scenarios**. It is an available workflow, **not a mandatory sequence for every request**. [Realization](../realization/README.md) is the second workflow; it makes approved scenarios executable and implements the behavior.

Zorba coordinates the selected roles and Contributor reviews. Specialists own their decisions, artifacts and authoritative sources. Planning ends **before executable tests and implementation**.

## Scope and intent

Zorba uses the [shared Intent Guide](../../guides/intent.md) to understand enough of the contributor's request to propose a route. **Intent is the human meaning of the request**, carried in Zorba's concise conversation summary. A durable `intent.md` is optional: the responsible specialist creates or updates one only when it helps execution, handover, traceability or review.

The Contributor may choose a single specialist, several specialists, or the complete Planning workflow. Zorba identifies **which roles are needed**, the existing approved inputs they can reuse, and any missing decision or verification evidence. It explains the route and checks the Contributor's authorization. A question or discussion does not by itself start the workflow or require artifacts.

For a new vertical feature such as Voice Entry, Product, System Analysis, Architecture, Design and Testing may all be useful. **Do not invoke a role or create a file merely to complete a checklist.** Reuse established product, requirements, architecture and design knowledge where it already answers the current slice.

## Focused artifacts, only when useful

For a feature, role-owned working artifacts can live in `ai_assistant/activities/feature/<feature>/`. They focus on the **selected feature slice**, referencing authoritative sources rather than copying them.

| Role | Possible feature artifact | Responsibility and authoritative reference |
| --- | --- | --- |
| **Product Engineer** | `product.md` | [Product definition](../../../docs/product_definition.md): specific user need, scope and product references |
| **System Analyst** | `requirements.md` | [System requirements](../../../docs/requirements/system_requirements.md) and relevant [requirements](../../../docs/requirements/): exact behavior and acceptance-condition IDs |
| **Architect** | `architecture.md` | [System architecture](../../../docs/architecture/README.md), affected subsystem documentation and ADRs: boundaries, responsibilities and decisions |
| **Designer** | `design.md` | Approved requirements, architecture and source contracts: focused structure, interfaces and important behavior without implementing it |
| **Tester** | **Test source files**, e.g. `tests/unit/test_*.py` or `tests/integration/test_*.py` | Requirement-linked scenarios placed at the appropriate unit, component or integration level in the **intended physical test structure** |

These names describe possible outputs, **not mandatory deliverables**. Each involved specialist first checks what already exists. Create or update an artifact when the activity needs a durable decision, handover or review. An unchanged authoritative source can simply be linked in the handover; **do not create a placeholder summary file**. When a focused artifact is useful, link to precise source sections or IDs and explain only this slice's decisions, open questions and implications.

The owner of an authoritative source maintains it: the Product Engineer updates product decisions, the System Analyst updates required behavior, and the Architect updates architectural structure when agreed knowledge changes. Review those changes with the Contributor. Feature artifacts reference these sources; they do not replace or duplicate them. The Designer keeps its design and actual contracts consistent with the approved boundaries.

## Human-readable scenarios in test source files

When the selected work needs verification—particularly when changing product behavior—the Tester derives test scenarios **from approved requirements and acceptance conditions**, using the design to select meaningful test boundaries. Favor focused unit tests where they demonstrate the behavior; use component or integration tests for boundaries or collaboration that unit tests cannot establish. Even a small behavior change may deserve a unit test.

**Do not create `test_cases.md`.** Put the stable test-case ID, clear name, relevant requirement ID(s), and **Given / When / Then** expected behavior directly in the intended test source file. During Planning these are **comment-only scenario declarations**, not test implementations. For example:

```python
# Test ID: TC-VOICE-003-01
# Requirement: VOICE-003
# Name: Correcting a sale preserves unrelated values
# Given a draft with a product and an amount
# When the user corrects only the amount
# Then the product remains unchanged and the corrected amount is shown
```

Use real, approved requirement IDs for the actual feature; the above is illustrative. **No executable test bodies, fake passing tests, imports, dependencies, fixtures, mocks or API calls** at this stage. A comment-only file is not an executed or passing test. In Realization, the Tester makes these **same files** executable, demonstrates meaningful RED, and the Implementer makes the tests GREEN. This avoids copying scenarios between Markdown and code.

If the requirements or chosen work do not need new scenarios, reuse the existing tests and references rather than creating files. The Tester raises missing or untestable expected behavior with the System Analyst instead of inventing it.

## Execution and review

Zorba coordinates only the stages needed for the authorized scope. When multiple stages are involved, follow their **dependencies**, not a fixed number of files:

1. **Product** (when needed): agree or reference the user outcome and product scope.
2. **Requirements** (when needed): specify or reference observable behavior and acceptance conditions.
3. **Architecture** (when needed): establish or reference the system and subsystem boundaries.
4. **Design** (when needed): establish or reference the detailed physical structure and contracts.
5. **Tester** (when needed): review requirement-based scenarios **directly in test source files**, without making them executable.

A specialist may proceed directly when its authoritative inputs already exist and are approved. When a stage produces or changes an artifact, Zorba presents its **focused PR** for Contributor review before starting work that depends on that change. If nothing changed, point to the existing source or decision; **do not require a PR for a no-op stage**. Keep PRs small (normally at most four changed files) and use the [review process](../../guides/reviewing.md).

Resolve unclear information through the [Engineering Questions Guide](../../guides/engineering_questions.md). Product questions go to the Product Engineer, who works with the Contributor. Do not silently expand scope or approve changes on the Contributor's behalf.

## Handover to Realization

Planning ends when **the selected planning work** has been reviewed, its important decisions and open questions are visible, and any needed human-readable scenarios are approved in their intended test files. A complete five-role run is **not** a prerequisite.

With separate Contributor authorization, Zorba passes the agreed outcome, exact authoritative references, relevant design contracts and existing scenario files to [Realization](../realization/README.md). The Tester automates approved scenarios **in place** to establish RED; the Implementer then makes them GREEN. Realization can also be invoked directly when sufficient approved inputs already exist. Missing prerequisites are routed to the relevant owner; they do not trigger an automatic full Planning run.
