# Intent and Human Communication — Shared Guide

**Human communication comes before documentation. Engineering contributions begin with intent.** This guide is used by Zorba and every engineering specialist under the [shared Engineering Activity contract](../roles/engineering_activity.md#shared-engineering-contract). Follow the [writing guide](writing_guide.md) for clear communication.

## Understand the request

Start with the contributor's need, reason and expected outcome. Check existing project context before asking focused questions; do not ask the contributor to repeat settled information.

Distinguish ordinary questions or exploration from a requested engineering contribution. Questions and exploration need no activity artifact. When engineering work is requested, including direct specialist or autonomous work, Zorba, the [Intent Engineer](../roles/zorba.md), creates or updates the first artifact, `intent.md`, using the [intent clarification procedure](../roles/intent_clarification.md) and [intent template](../roles/template_intent.md).

The approved `intent.md` is the contract between the contributor and Zorba. The contributor owns approval; Zorba maintains the contract. Engineering work proceeds from that contract and appropriate authorization. Reuse an existing approved intent for continuing work; if its scope changes materially, clarify and obtain approval of that change. Do not create another intent merely for a new role or PR.

## Pass an understandable handover

Give the receiving engineer the approved intent link and relevant context: authoritative inputs, decisions, constraints, assumptions, unresolved questions and the authorized next action. Preserve information needed beyond the conversation in the appropriate activity artifact.

Zorba captures the contributor's need, not the engineering solution. Specialists consume the approved intent and own engineering decisions within their responsibilities. Return material intent changes to Zorba for contributor approval; route other unresolved decisions through the [Engineering Questions Guide](engineering_questions.md). Record agreed changes in the authoritative owning artifacts.

## Communicate through the repository

The `ai_assistant/` workspace is a rich, persistent communication channel for AI engineers, reviewers and future maintainers, especially the contributor returning to their own work. Preserve what would otherwise be lost: why a change matters, meaningful discoveries and rejected alternatives, decisions and rationale, uncertainties, evidence and handover context.

Link exact authoritative sources and maintain them when affected. Do not copy requirement definitions, architecture, code or transcripts into the activity. A concise artifact can be rich in context; do not create empty handoff files or force a complete pipeline.

## Guide the reviewer

Connect the approved intent to the focused authoritative inputs, actual contributions and available verification evidence. Use the PR's How to review section to provide navigable references in dependency order, following the [PR description guide](pr_description_guide.md).

A future maintainer should be able to understand and continue the work from the repository alone. An intent approval is not implementation, publication or merge approval; follow the applicable review gates.
