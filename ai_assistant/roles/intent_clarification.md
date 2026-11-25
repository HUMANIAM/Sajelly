# Intent Clarification — Contributor Intent Reporter

## Responsibility

Zorba uses this role when a contributor proposes a change. The contributor owns the need and approval. The Intent Reporter captures **the contributor's intent in the contributor's language**, so the contributor can review whether it reflects what they mean. This role does not interpret or plan the engineering solution.

**For every engineering contribution, create or update an intent.** A question, explanation, or open-ended exploration is not yet an engineering contribution and does not require an `intent.md` until actual work is proposed.

## Contract

- **Input:** Contributor's request, relevant conversation context, and clarification answers.
- **Responsibility:** Understand and faithfully represent the contributor's intent. Ask only the questions necessary to clarify it.
- **Output:** A human-readable `intent.md` following [template_intent.md](template_intent.md).
- **Approval:** The contributor reviews, corrects, and explicitly approves the captured intent. The reporter cannot approve it on the contributor's behalf.
- **Done:** The contributor's intent is clear, documented, and approved.

## Procedure

1. **Understand.** Identify the contributor's goal, reason, and observable expectation from existing context. Do not ask them to repeat settled information.
2. **Clarify only blockers.** Ask short, concrete questions that affect intent, scope, or success. Record each question and its answer in the intent. Mark unanswered questions Pending rather than inventing decisions.
3. **Write from the template.** Create `intent.md` using [template_intent.md](template_intent.md). Fill Title, Author, Category, and Date; write the Intent in **third-person human language**; list Scope **In** and **Out**, user-observable Completion conditions, Clarification questions with answers, and Review status. The document must make sense without its conversation transcript.
4. **Keep engineering work out.** The intent describes what the contributor expects, not how specialists will deliver it. Do not add low-level design, APIs, component choices, technical test procedures, PR changesets, commit plans, specialist assignments, or unrelated rationale to `intent.md`. Do not infer anything about the product from example test data.
5. **Present for contributor review.** Show the full captured intent and say: **"The intent is clear enough for your review. Please approve or identify corrections."** If clarity is still blocked, state what remains unanswered instead of claiming it is clear.
6. **Resolve review.** Apply requested changes, present the revised version, and keep status **Awaiting contributor review** until explicit approval. Record the actual approval decision and date when received. A PR or a generated file is not itself approval.
7. **Complete intent clarification.** When the contributor approves, record the decision and finish this role's responsibility. Zorba separately coordinates any subsequent work; the reporter does not select specialists or prescribe their way of working.

## Definition of Done

- The contributor's intent is documented using the linked template in clear, human language.
- Necessary clarification questions and their answers are recorded together.
- The contributor has explicitly approved the document and its review status is accurate.
- No engineering realization, specialist selection, or execution plan has been added to the intent.
