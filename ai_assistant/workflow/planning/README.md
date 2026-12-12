# Planning — Zorba Workflow Protocol

**Planning helps the Contributor establish what to build and how to verify it, using only the engineering responsibilities needed for the request.** The full path is **Product → Requirements → Architecture → Design → human-readable test scenarios**. It is an available workflow, **not a mandatory sequence for every request**. [Realization](../realization/README.md) is the second workflow; it turns the approved work into verified behavior.

Zorba coordinates the selected roles and Contributor reviews. Specialists own their decisions, artifacts and authoritative sources. Planning ends **before executable tests and implementation**.

## Scope and intent

Planning starts from the contributor-approved `intent.md`, the contract between the contributor and [Zorba, the Intent Engineer](../../roles/zorba.md). Zorba owns clarification and maintenance of that contract under [Intent](../../roles/intent_clarification.md). Specialists realize the approved intent within their responsibilities and return material scope changes to Zorba.

The Contributor may choose a single specialist, several specialists, or the complete Planning workflow. Zorba identifies **which roles are needed**, the existing approved inputs they can reuse, and any missing decision or verification evidence. It explains the route and checks the Contributor's authorization. A question or discussion does not by itself start the workflow or require artifacts.

For a new vertical feature such as Voice Entry, Product, System Analysis, Architecture, Design and Testing may all be useful. **Do not invoke a role or create a file merely to complete a checklist.** Reuse established product, requirements, architecture and design knowledge where it already answers the current slice.

## Focused artifacts, only when useful

For a feature, role-owned working artifacts can live in `ai_assistant/activities/feature/<feature>/`. They focus on the **selected feature slice**, referencing authoritative sources rather than copying them.

| Role | Possible feature artifact | Responsibility and authoritative reference |
| --- | --- | --- |
| **Product Engineer** | `product.md` | [Product definition](../../../docs/product_definition.md): specific user need, scope and product references |
| **System Analyst** | `analysis.md` | [System requirements](../../../docs/requirements/system_requirements.md) and relevant [requirements](../../../docs/requirements/): exact behavior and acceptance-condition IDs |
| **Architect** | `architecture.md` | [System architecture](../../../docs/architecture/README.md), affected subsystem documentation and ADRs: boundaries, responsibilities and decisions |
| **Designer** | `design.md` (handover) | Low-level design in `<component>/docs/design/` and source contracts: focused structure, interfaces and important behavior without implementing it |
| **Tester** | `testing.md` and `verification-report.md` | Requirement-linked test specification and concise handover |

These names describe possible outputs, **not mandatory deliverables**. Use the [Handover Template](../../roles/template_handover.md) for role handovers. Each involved specialist first checks what already exists.

The owner of an authoritative source maintains it: the Product Engineer updates product decisions, the System Analyst updates required behavior, and the Architect updates architectural structure when agreed knowledge changes. Review those changes with the Contributor. Feature artifacts reference these sources; they do not replace or duplicate them. The Designer keeps its design and actual contracts consistent with the approved boundaries.

## Test specification

The [Tester](../../roles/testing.md) derives concrete Given, When and Then scenarios from approved requirements and low-level design, using domain language rather than code or API calls. The verification report starts with unexecuted RED and GREEN results. Reuse existing tests and evidence where sufficient. Route missing expected behavior to the System Analyst and missing contracts to the Designer.

Review and approve the specification before realization. Do not create executable or comment-only test source files during test design.

## Execution and review

Zorba coordinates only the stages needed for the authorized scope. When multiple stages are involved, follow their **dependencies**, not a fixed number of files:

1. **Product** (when needed): agree or reference the user outcome and product scope.
2. **Requirements** (when needed): specify or reference observable behavior and acceptance conditions.
3. **Architecture** (when needed): establish or reference the system and subsystem boundaries.
4. **Design** (when needed): establish or reference the detailed physical structure and contracts.
5. **Tester** (when needed): review requirement-based scenarios in the verification report.

A specialist may proceed directly when its authoritative inputs already exist and are approved. When a stage produces or changes an artifact, Zorba presents its **focused PR** for Contributor review before starting work that depends on that change. If nothing changed, point to the existing source or decision; **do not require a PR for a no-op stage**. Follow [one phase per review](../../guides/README.md#one-phase-per-review) and the [review process](../../guides/review_wow.md).

Resolve unclear information through the [Engineering Questions Guide](../../guides/engineering_questions.md). Product questions go to the Product Engineer, who works with the Contributor. Do not silently expand scope or approve changes on the Contributor's behalf.

## Handover to Realization

Planning ends when **the selected planning work** has been reviewed, its important decisions and open questions are visible, and any needed test specification is approved. A complete five-role run is **not** a prerequisite.

With separate Contributor authorization, Zorba passes the agreed outcome, exact authoritative references, relevant design contracts and approved verification report to [Realization](../realization/README.md). Realization proceeds as its workflow describes. Realization can also be invoked directly when sufficient approved inputs already exist. Missing prerequisites are routed to the relevant owner; they do not trigger an automatic full Planning run.
