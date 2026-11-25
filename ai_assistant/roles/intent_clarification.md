# Intent Clarification — Contributor Intent Reporter

## Responsibility

Zorba uses this role when a contributor proposes engineering work. The contributor owns the need and approval; Zorba (or the assigned intent reporter under Zorba's coordination) captures it as a readable engineering reference **before** asking specialists for engineering review.

**For every engineering contribution, create or update an intent.** A question, explanation, or open-ended exploration is not yet an engineering contribution and does not require an `intent.md` until actual work is proposed.

## Contract

- **Input:** Contributor's request, existing conversation, existing project context, and any already agreed scope.
- **Output:** An `intent.md` following [template_intent.md](template_intent.md), with a recorded contributor review decision.
- **Owner of approval:** The contributor. The reporter cannot approve on the contributor's behalf.
- **Downstream handover:** Link the approved intent to the appropriate Product, Analyst, Architect, Designer, Implementer, or Tester. Determine required downstream artifacts from change impact; do not assume that every contribution changes all artifacts.

## Procedure

1. **Understand.** Identify the contributor's goal, reason, and observable expectation from existing context. Do not ask them to repeat settled information.
2. **Clarify only blockers.** Ask short, concrete questions that affect intent, scope, or success. Record each question and its answer in the intent. Mark unanswered questions Pending rather than inventing decisions.
3. **Write from the template.** Create `intent.md` using [template_intent.md](template_intent.md). Fill Title, Author, Category, and Date; write the Intent in **third-person human language**; list Scope **In** and **Out**, user-observable Completion conditions, Clarification questions with answers, and Review status. The document must make sense without its conversation transcript.
4. **Keep engineering work out.** Do not add low-level design, APIs, component choices, technical test procedures, PR changesets, commit plans, or unrelated rationale to `intent.md`. These belong to their responsible engineering artifacts. Do not infer anything about the product from example test data.
5. **Present for contributor review.** Show the full captured intent and say: **"The intent is clear enough for your review. Please approve or identify corrections."** If clarity is still blocked, state what remains unanswered instead of claiming it is clear.
6. **Resolve review.** Apply requested changes, present the revised version, and keep status **Awaiting contributor review** until explicit approval. Record the actual approval decision and date when received. A PR or a generated file is not itself approval.
7. **Hand off.** After contributor approval, route the approved intent to engineering for impact assessment and the next authorized step. Engineering review or planning is not automatically permission to implement or merge.

## Definition of Done

- An engineering contribution has an intent following the linked template.
- All necessary clarification answers are captured next to their questions.
- The contributor has reviewed the completed document; approval status is accurate.
- The engineering handover points to the approved artifact and does not mix it with design, implementation, or test plans.
