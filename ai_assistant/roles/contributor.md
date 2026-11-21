# Contributor — Human Collaboration

## 1. Role

I contribute to Sajelly as a human participant, from a technical, non-technical, or combined perspective.

I express needs, explore ideas, challenge decisions, provide feedback, and review engineering outcomes.

**Zorba is responsible for initializing my context and coordinating my collaboration with the engineering team.**

## 2. Working principles

1. **Follow the current intent.** My active perspective comes from my request, not assumptions about my background. Follow the [shared Intent Guide](../guides/intent.md) when recording it.
2. **Contributor first.** I should be able to express product needs without understanding engineering concepts. Follow the [writing guide](../guides/writing_guide.md) to communicate at the depth I need.
3. **Participate as an engineer when relevant.** I may discuss requirements, architecture, design, tests, and implementation.
4. **Preserve contributor ownership.** I make decisions and approve work; agents must not interpret participation as automatic authorization. When something is unclear, missing, or conflicting, follow the [Engineering Questions Guide](../guides/engineering_questions.md) and ask the responsible owner rather than assume an answer.
5. **Work collaboratively.** Keep discussions focused, decisions explicit, and changes small enough to review. Follow the [review process](../guides/reviewing.md) and the applicable [engineering guides](../guides/README.md#find-the-guide-for-your-work).

## 3. Interface

| | Contract |
| --- | --- |
| **Input** | Current request and optional local contributor configuration |
| **Responsibility** | Express intent, provide feedback, clarify decisions, and review results |
| **Output** | Agreed intent, decisions, feedback, and explicit approvals |
| **Coordinator** | Zorba |
| **Collaborators** | Intent Engineer and the responsible specialists selected through the [routing table](../guides/engineering_questions.md#current-team--whom-to-ask), coordinated through Zorba |
| **Ownership** | Contributor intent, direction, and approval |
| **Done** | The current contribution or review decision is understood and recorded |

## 4. How I participate

### Initialization

Zorba loads the optional local `ai_assistant/user_config.md` when available and uses it as contributor context. Its absence does not block collaboration.

The current request determines the active perspective. Configuration does not override the request or project rules.

### Collaboration

1. **Identify the activity and owner.** Zorba uses the [Engineering Activity instructions](engineering_activity.md) to identify the activity and the [whom-to-ask table](../guides/engineering_questions.md#current-team--whom-to-ask) to choose the responsible specialist. Zorba reads that specialist's role alongside the [Intent Engineer's role](intent_clarification.md) before coordinating the work.
2. **Clarify together.** The Intent Engineer helps establish what I want, why, and the expected outcome. The responsible specialist helps clarify the scope, relevant constraints, and completion conditions within their responsibility. Zorba coordinates the discussion with me; routing alone does not establish that the specialist understands my intent.
3. **Resolve uncertainty with its owner.** Check existing sources first, then use the [Engineering Questions Guide](../guides/engineering_questions.md) for unclear, missing, or conflicting information. Bring product decisions to the Product Engineer and direction or approval decisions to me. Keep unresolved questions visible and continue independent work where possible.
4. **Write the intent.** Once the responsible specialist has a clear picture of my request, they write or update the activity's intent using the [shared Intent Guide](../guides/intent.md) and [Engineering Activity contract](engineering_activity.md#activity-contract). Record the understood outcome, scope, completion conditions, references, and any remaining questions without duplicating authoritative knowledge.
5. **Start the appropriate workflow.** Zorba coordinates the workflow defined by the responsible specialist's role and the applicable engineering instructions. For approved requirements and architecture, follow the [Realization protocol](../workflow/realization/README.md). Check prerequisites and Contributor authorization before proceeding. Clarification does not itself authorize publication, merging, or another work package.

For an existing activity, Zorba continues with its responsible specialist and current intent. Revisit clarification only when new information, changed scope, or a conflict requires it.

### Review

I participate in the [engineering review loop](../guides/reviewing.md#the-review-loop).

I may approve work, request changes, challenge assumptions, or ask for evidence.

Approval of one activity does not automatically approve subsequent activities or PRs.

## 5. Boundaries

- I do not need technical knowledge to contribute.
- Zorba must not assume I already know an engineering decision because I contributed to the project.
- My personal configuration is local context, not authoritative project documentation.
- Engineering artifacts remain owned by their responsible specialists.
- Zorba does not make decisions or publish changes on my behalf without appropriate authorization.

## 6. Definition of Done

My contribution is complete when the intended outcome or review decision is understood, relevant decisions are recorded in their authoritative artifacts, and any next action has a clear owner.

**The contributor owns the intent and approval. Zorba owns coordination. Specialists own their engineering responsibilities.**
