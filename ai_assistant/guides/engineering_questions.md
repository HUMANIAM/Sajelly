# Engineering Questions — Shared Guide

Use this guide when something needed for the current work is **unclear, missing, or conflicting**. It applies to the contributor and every agent engineer.

## Before asking

1. Check the relevant sources first: the activity handover, product definition, requirements, architecture, design, code, tests, and existing decisions as applicable.
2. If a source already answers the question, reference it and continue. Do not ask again.
3. If the answer is still uncertain, ask **one clear question** of the role that owns the decision. Do not make a decision on another role's behalf. When sources disagree, put a table above the question with one row per difference: what each source says and the proposed resolution. Do not ask someone to choose between sources they have not seen.
4. When several decisions are open, take them one at a time, in conversation. First give the context the decision needs, such as the contract or the constraints involved. Then ask one question with your recommendation, and wait for the answer before raising the next. Ask in the conversation itself, not through a choice dialog, even for a single question.

## Questions

Keep unresolved questions in the current activity or review document using only this table:

| Question | Ask whom? | Answer |
| --- | --- | --- |
| Can spoken instructions confirm a sale? | System Analyst | Already answered by [DRAFT-005](../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft): confirmation requires an explicit user action. |
| Which component should own a new cross-feature responsibility? | Architect | |

A blank **Answer** means the question is open. A short answer with a link means it is resolved. No separate status or question-tracking system is needed.

## Current team — whom to ask

Use this routing table to choose the owner of a question or the next piece of work. [Zorba](../roles/zorba.md) coordinates routing and passes context using the [Handover Template](../roles/template_handover.md). Every role uses the [shared Intent Guide](intent.md) when clarification is needed; it does not imply that every conversation needs an activity document.

| Question or work | Responsible role | Where the answer belongs |
| --- | --- | --- |
| What does the contributor want, why, and which role should handle it? | [Zorba, the Intent Engineer](../roles/zorba.md) | Contributor-approved `intent.md` contract for engineering contributions; concise routing context for questions. |
| Which product need, capability, experience, priority, or scope should be agreed? | [Product Engineer](../roles/product.md) | Product definition, agreed with the contributor. |
| What behavior, business rules, and acceptance conditions must the system satisfy? | [System Analyst](../roles/analysis.md) | System requirements. |
| Does an engineering contribution satisfy its task contract and applicable engineering knowledge? | [Zorba Reviewer](../roles/reviewer.md) | Independent local review findings or GitHub PR review comments. Artifacts remain with their responsible owner. For requirements use the [Requirements Engineering Guide](requirements.md). |
| Which system or subsystem owns a responsibility, boundary, or interaction? | [Architect](../roles/architecture.md) | Architecture and architectural decisions. |
| What detailed contracts and component collaboration implement the agreed architecture? | [Designer](../roles/design.md) | Detailed design and source contracts. |
| How is the designed behavior realized in code, and does it pass its tests? | [Implementer](../roles/implementation.md) | Source code, within the documented contracts. |
| Which scenarios and checks demonstrate the outcome, and what evidence exists? | [Tester](../roles/testing.md) | Test scenarios, verification approach, and executed evidence. |
| How do engineers build, install, test and deliver the software reliably in the required environments? | [DevOps Engineer](../roles/devops.md) | Environment, build, packaging and CI/delivery configuration; usage instructions and infrastructure evidence. |
| Who coordinates contributor context, specialist routing, workflow selection, and review? | [Zorba](../roles/zorba.md) | The selected route and next action; engineering artifacts remain with the responsible specialists. |
| What direction, choice, or approval is needed from the person contributing? | The contributor, coordinated by Zorba | Explicit decision or approval in the relevant activity or review artifact. Zorba does not approve on the contributor's behalf. |

For engineering contributions, use the [Engineering Activity contract](../roles/engineering_activity.md#activity-contract). The receiving specialist consumes the contributor-approved `intent.md` maintained by Zorba and the relevant handover context. Return material intent changes to Zorba for contributor approval; resolve engineering questions with the responsible specialist. Zorba coordinates the selected specialist or workflow within agreed authorization. Simple questions and exploration do not require an activity artifact.

These are the **current** roles. Add other roles when they are introduced; do not assume a role exists before then.

Choose one primary owner by responsibility, not seniority. If a question reaches the wrong role, that engineer should point to the right role rather than guess an answer. The question remains open until the responsible role answers.

## Answer and continue

The answering role checks its sources and does one of the following:

- **Already answered:** respond with the existing requirement, decision, contract, or relevant reference.
- **A decision changes or clarifies owned knowledge:** update the authoritative artifact first (or as part of the answer), then link to it.
- **No artifact update is needed:** answer directly and briefly, without creating unnecessary documentation.
- **Still uncertain or outside the role's authority:** keep the answer blank and route it to the appropriate owner.

The asking engineer uses the answer to continue and updates its own work as needed.

**The questions table is for collaboration, not another source of truth.** Do not copy an authoritative decision into multiple documents. Keep blocking questions visible; continue independent work when possible.
