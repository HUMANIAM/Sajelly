# Engineering Questions — Shared Guide

Use this guide when something needed for the current work is **unclear, missing, or conflicting**. It applies to every human and agent engineer.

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

## Who answers?

Route questions by **decision ownership**, not seniority:

- **User / Product Manager, through the Intent Engineer:** intended product outcome, priorities, and scope.
- **System Analyst:** required behavior, business rules, and acceptance conditions.
- **Architect:** system and subsystem responsibilities, boundaries, and architectural decisions.
- **Designer:** detailed contracts and collaborations within the approved architecture.
- **Implementer:** implementation choices within the accepted design.
- **Tester:** verification approach and evidence.

Use one primary owner for each question. Other roles may contribute, but do not silently change their artifacts.

## Answer and continue

The answering role checks its sources and does one of the following:

- **Already answered:** respond with the existing requirement, decision, contract, or relevant reference.
- **A decision changes or clarifies owned knowledge:** update the authoritative artifact first (or as part of the answer), then link to it.
- **No artifact update is needed:** answer directly and briefly, without creating unnecessary documentation.
- **Still uncertain or outside the role's authority:** keep the answer blank and route it to the appropriate owner.

The asking engineer uses the answer to continue and updates its own work as needed.

**The questions table is for collaboration, not another source of truth.** Do not copy an authoritative decision into multiple documents. Keep blocking questions visible; continue independent work when possible.
