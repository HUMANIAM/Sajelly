# Engineering questions

Check the owning artifact before asking. If it does not answer your question, ask the role that owns the decision. Give the relevant context, evidence and your recommendation. Ask one question at a time in conversation.

## Who to ask

| I am | I ask | About |
|---|---|---|
| [Zorba: Goal and plan](../roles/zorba.md) | Author; relevant specialist | Intent and plan |
| [Product Engineer](../roles/product.md) | Author | Product needs and choices |
| [System Analyst](../roles/analysis.md) | Product Engineer; Tester | Product meaning; acceptance evidence |
| [Architect](../roles/architecture.md) | System Analyst | Required behavior |
| [Designer](../roles/design.md) | Architect | Responsibilities and boundaries |
| [Tester](../roles/testing.md) | System Analyst; Designer | Expected behavior; testable interfaces |
| [Realization Engineer](../roles/realization.md) | Designer; Tester | Production and test designs |
| [Reviewer](../roles/reviewer.md) | Contributing role | Claims, changes and evidence |
| [DevOps Engineer](../roles/devops.md) | Relevant specialist | Build, delivery and operational contracts |

Any role can ask the **author** directly. The author is the human who gives the intent, reviews the work, provides feedback and accepts the outcome. An AI assistant acts in a Zorba role on the author's behalf.

Follow the decision's ownership. If you cannot answer, route the question to the owner rather than guess. When sources conflict, show the relevant differences and your proposed resolution. The answering role links its existing answer or updates its authoritative artifact when necessary.

## Open questions

Record unresolved decisions in the activity or [handover](../contribution/handover.md).

| Question | Ask whom? | Answer |
|---|---|---|
| I used the approved interface and kept storage unchanged. Is that what you want? | Author | |

A blank answer means the question is open. Link the agreed answer when resolved.

In author-authorized auto mode, make provisional decisions within the delegated scope to continue. State what you assumed and what you did, then ask for confirmation in the handover. Do not treat silence as approval or change approved intent, contracts or acceptance gates without authorization. If a decision is outside the delegation or blocks safe progress, stop that part and ask; continue independent work where possible.

Keep decisions in their owning artifact, not in a second source of truth.
