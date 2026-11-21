# Engineering Questions — Shared Guide

Use this guide when something needed for the current work is **unclear, missing, or conflicting**. It applies to the contributor and every agent engineer.

## Before asking

1. Check the relevant sources first: the activity handover, product definition, requirements, architecture, design, code, tests, and existing decisions as applicable.
2. If a source already answers the question, reference it and continue. Do not ask again.
3. If the answer is still uncertain, ask **one clear question** of the role that owns the decision. Do not make a decision on another role's behalf.

## Questions

Keep unresolved questions in the current activity or review document using only this table:

| Question | Ask whom? | Answer |
| --- | --- | --- |
| Can spoken instructions confirm a sale? | System Analyst | Already answered by [DRAFT-005](../../docs/requirements/drafts.md#draft-005--confirm-reviewed-draft): confirmation requires an explicit user action. |
| Which component should own a new cross-feature responsibility? | Architect | |

A blank **Answer** means the question is open. A short answer with a link means it is resolved. No separate status or question-tracking system is needed.

## Current team — whom to ask

Use this routing table to choose the owner of a question or the next piece of work. Zorba uses it to coordinate the contributor's activity, following the [contributor collaboration flow](../roles/contributor.md#collaboration). Read the selected role's instructions alongside Zorba's [Intent Clarification instructions](../roles/intent_clarification.md) when clarifying a new activity.

| Question or work | Responsible role | Where the answer belongs |
| --- | --- | --- |
| What does the contributor want, why, and how is that intent recorded? | Zorba's [Intent Clarification component](../roles/intent_clarification.md) | Clarifies with the contributor and responsible specialist, then writes and maintains the activity intent under the [Intent Guide](intent.md). |
| Which product need, capability, experience, priority, or scope should be agreed? | [Product Engineer](../roles/product.md) | Product definition, agreed with the contributor. |
| What behavior, business rules, and acceptance conditions must the system satisfy? | [System Analyst](../roles/analysis.md) | System requirements. |
| Which system or subsystem owns a responsibility, boundary, or interaction? | [Architect](../roles/architecture.md) | Architecture and architectural decisions. |
| What detailed contracts and component collaboration implement the agreed architecture? | [Designer](../roles/design.md) | Detailed design and source contracts. |
| Which scenarios and checks demonstrate the outcome, and what evidence exists? | [Tester](../roles/testing.md) | Test scenarios, verification approach, and executed evidence. |
| Who coordinates contributor context, specialist routing, workflow selection, and review? | Zorba through the [Contributor role](../roles/contributor.md) | Current activity and next action; Intent Clarification owns its intent writing. |
| What direction, choice, or approval is needed from the person contributing? | The contributor, coordinated by Zorba | Explicit decision or approval in the relevant activity or review artifact. Zorba does not approve on the contributor's behalf. |

Describe the activity using the [Engineering Activity contract](../roles/engineering_activity.md#activity-contract). The routing table identifies responsibility; each linked role owns how it performs its work. Once the contributor and specialist have clarified the activity, Zorba's Intent Clarification component records the intent. Zorba then coordinates the specialist's applicable workflow within agreed authorization.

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
