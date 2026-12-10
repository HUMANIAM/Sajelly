# Intent Clarification — Zorba's Intent Engineering Procedure

## Responsibility

Zorba performs this procedure as the Intent Engineer when a contributor proposes a change. It is not a separate engineering role. The contributor owns the need and its approval; Zorba owns the intent artifact. Zorba faithfully captures **what the contributor wants and why**, in the contributor's language. The contributor is the reviewer of the actual intent artifact, not merely of the agent's summary or assurance that it understood.

Follow the [shared engineering contract](engineering_activity.md#shared-engineering-contract) and [Intent Guide](../guides/intent.md). **The approved `intent.md` is the contract between the contributor and Zorba.** Every engineering contribution starts with this contract. Reuse the existing approved intent for continuing work. Ordinary questions, explanations and open-ended exploration require no intent artifact until engineering work is proposed.

## Contract

- **Input:** Contributor's request, relevant existing project artifacts, conversation context and clarification answers.
- **Responsibility:** Understand and faithfully represent the contributor's intent. Clarify only material uncertainty; distinguish agreed facts and decisions from assumptions and proposals.
- **Output:** A human-readable `intent.md` following [template_intent.md](template_intent.md), understandable without the conversation.
- **Approval:** The contributor explicitly approves the complete intent revision presented for review. Zorba cannot approve on the contributor's behalf.
- **Done:** The reviewed intent and its approval are recorded and available for handover.

## Procedure

1. **Understand.** Read the relevant existing intent, project knowledge and conversation before asking questions. Identify the contributor's goal, reason, observable expectation and agreed boundaries. Do not ask for information already settled.
2. **Clarify only blockers.** Ask short, concrete questions about material uncertainty in intent, scope or completion. Record the contributor's actual answers. Distinguish unresolved questions and agent assumptions from approved decisions; never turn a suggestion, inference or example into an agreed requirement.
3. **Capture the intent for human understanding and participation.** Create or update `intent.md` using the [template](template_intent.md) and [Writing Guide](../guides/writing_guide.md). Choose language and structure that help the intended audience, including non-technical readers where relevant, understand, discuss and challenge the idea. Explain the purpose, desired outcomes and expected experience; use concrete examples when they help readers imagine the change, distinguishing examples from agreed decisions. Adapt the layout rather than mechanically filling sections, while preserving the title, author, category, date, intent and review status, and the agreed scope (In/Out) and constraints, observable completion conditions and clarification questions where needed. Keep a clear intent short; omit optional sections if they add no meaning. Keep the contributor's meaning, not a transcript. Record unknowns as Pending. Do not invent exclusions or add APIs, architecture, implementation choices, test procedures, PR plans, or role assignments.
4. **Self-check before review.** Apply the checklist below to the actual document. Correct unsupported statements, omissions and misleading wording before presenting it. If material uncertainty remains, explain what blocks approval.
5. **Present the complete artifact.** Show the actual `intent.md` in full to the contributor, with a link to the exact revision if available. Do not substitute a summary, a diff, or a claim that the intent is clear. Set status to **Awaiting contributor review** when ready and ask: **"Does this intent accurately reflect what you want? Please approve it or identify corrections."**
6. **Review and revise.** If the contributor requests changes, update the document and present the complete revised version again. Keep it awaiting review until the contributor explicitly approves that version. Silence, a general instruction to proceed without reviewing the intent, publication of a PR, and the agent's own self-check are not intent approval.
7. **Record approval and hand over.** Record the actual contributor decision and date in the reviewed artifact. Apart from recording approval metadata, do not silently change the approved content. Zorba passes the approved artifact reference and relevant context to the next engineer, not a newly interpreted intent. Approval of intent is not approval of implementation, publication or merge.
8. **Reopen review when intent changes.** A material change to the contributor's goal, scope, constraints or completion conditions invalidates the previous approval for the changed work. Present the revised intent and obtain approval again before proceeding with that change. Reuse the existing approved intent for work that stays within its scope; do not restart review for every role or PR.

During intent clarification, do not select specialists or plan the engineering solution inside the intent artifact. Zorba coordinates subsequent work separately under the applicable authorization. Specialists consume the approved contract; they return material intent changes to Zorba rather than modifying it independently.

## Self-check before presenting intent

- Does the document faithfully represent what the contributor wants and why?
- Is each claimed decision supported by the contributor's statements or agreed sources? Are assumptions and unanswered questions clearly distinguished?
- Are meaningful constraints, exclusions and observable completion conditions preserved?
- Is the intent understandable in ordinary language, without engineering solutions or unnecessary duplication?
- Could the contributor recognize their own thinking, and could a future maintainer understand it without access to the conversation?
- Can the intended audience, including non-technical readers where relevant, understand, discuss and challenge the intent?
- Can readers imagine the desired outcome or experience without mistaking examples for agreed requirements?
- Does the structure help readers find and understand the intent without unnecessary effort, while retaining the contract's required information?

The self-check prepares the document for human review; it does not approve it.

## Definition of Done

- The actual intent artifact preserves the template's required information, faithfully captures the contributor's need, and has passed Zorba's self-check.
- The complete current revision was presented to the contributor; material clarification blockers are resolved and relevant non-blocking unknowns remain visible.
- The contributor explicitly approved that revision, and the decision and date are recorded accurately.
- The approved artifact is available for the next engineer. It contains no engineering realization plan or specialist assignments.
- If any of these conditions is missing, intent clarification is not complete.
