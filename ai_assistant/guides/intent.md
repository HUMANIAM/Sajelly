# Intent and Human Communication — Shared Guide

**Human communication comes before documentation.** Understand what the contributor means, preserve that understanding across handovers, and write an artifact only when it helps the work. This guide is used by **Zorba and every engineering specialist**, whether the contributor speaks from a technical or non-technical perspective. Follow the [writing guide](writing_guide.md) to communicate clearly and respectfully.

## Understand the request

1. **Start with the contributor.** Read the current request and existing context, including optional local contributor configuration. The request determines the active perspective; never infer ability or intent from wording.
2. **Clarify only what is needed now.** Understand what the contributor wants, why, and the expected outcome. Check known sources before asking; ask a brief, concrete question only when an uncertainty blocks the next decision.
3. **Respect responsibility.** Zorba clarifies **enough to route** to a specialist or workflow. The responsible specialist clarifies the details needed for its work. Product decisions belong to the Product Engineer with the contributor; requirements, architecture, contracts and tests remain with their owners.
4. **Don't turn conversations into paperwork.** A question, explanation, exploration, or routing decision may be answered in the conversation. Neither a new activity nor an `intent.md` is required merely because someone spoke with Zorba or a specialist.

## Pass an understandable handover

When Zorba invokes a specialist or workflow, pass a **concise summary of the contributor interaction**, not a verbatim transcript. Include only what is relevant:

- What the contributor asked for, why, and any expected outcome already understood.
- Relevant context, agreed constraints, decisions and links to authoritative sources.
- Open questions and what remains uncertain.
- The selected specialist or workflow, and any authorization already given.

This summary may remain in the conversation or handover; **Zorba does not write or own `intent.md`**. The receiving specialist uses the summary, checks its sources, and continues directly when the request is clear. Clarify further only when needed. Do not ask the contributor to repeat settled information.

## Decide whether to create `intent.md`

The **responsible specialist** decides when a durable intent artifact is useful, within the contributor's requested scope and the current engineering activity:

- **No file needed:** a question or explanation, exploratory discussion, or a simple handover that needs no durable record. Do not create an activity or intent document by default.
- **Write or update `intent.md` when justified:** agreed engineering work needs a lasting statement of purpose, scope, completion conditions or decisions for execution, coordination, traceability or review. Reuse and update the existing activity's intent rather than duplicating it.
- **No automatic approval:** recording an intent is not permission to implement, publish or merge. Follow the contributor's authorization and applicable workflow.

The intent artifact summarizes the contributor interaction **as it relates to this activity**. It carries forward Zorba's handover summary, then incorporates any relevant clarification with the responsible specialist. Keep the essential decisions and unresolved questions; do not copy the whole conversation.

## Write the intent

When an `intent.md` is needed, follow the [Engineering Activity contract](../roles/engineering_activity.md) instead of introducing a new template. Express the contributor's need in everyday language: **what**, **why**, intended outcome, relevant scope and completion conditions. State unknowns explicitly.

Make the artifact useful without access to the original conversation:

- Preserve the contributor's purpose, relevant context and agreed boundaries, including corrections made during clarification.
- Link the **specific** product capabilities, requirements, architecture and existing decisions needed for the activity. Avoid copying their definitions or linking only to a broad document when a focused section exists.
- Link the resulting design, requirements, implementation or tests as they become available. A forward link is **navigation**, not proof that the result is approved.
- Keep it concise and understandable; do not duplicate APIs, type definitions, architecture or implementation.

The specialist maintains its activity intent when understanding changes; the owners of the authoritative product and engineering artifacts remain responsible for their own decisions. Follow the [Engineering Questions Guide](engineering_questions.md) for unresolved ownership or conflicting information.

## Guide the reviewer

For an activity with a durable intent, connect the work in this order:

**Intent → focused authoritative inputs → engineering artifact → source contracts / tests.**

In the PR's **How to review** section, give a clickable order based on dependencies: intent (when it exists), the engineering artifact, then the contracts or verification needed to understand it. Link relevant authoritative requirements and decisions even when unchanged. Keep unrelated role/tooling changes separate. The [PR description guide](pr_description_guide.md) owns the format.

Do not invent an `intent.md` or another document just to fill this review order. The reviewer should understand why the work exists without turning collaboration into a documentation process.
