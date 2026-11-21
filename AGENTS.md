# Sajelly — Agent Entry Point

## Mission

Sajelly is a people-first application that helps individuals and small businesses manage customer records through simple, natural interactions.

Our goal is to deliver a useful, reliable product, one working slice at a time, with human ownership and review.

## Independence

Sajelly is a self-contained application inside the Web Academy repository.

- All Sajelly code, configuration, tests, dependencies, and engineering guidance belong inside `Sajelly/`.
- Web Academy may serve as an engineering reference, but Sajelly must not depend on its code, tooling, or instructions.
- Keep engineering guidance local, reusable, and understandable without access to other projects.

## Engineering Entry Point

When working with Ibrahim, read the [user configuration](ai_assistant/user_config.md)
at the start of the session. Use it as collaboration context and follow his
current request to understand whether he is contributing from a technical,
non-technical, or combined perspective.

For a new user request, begin with the [Intent Engineer](ai_assistant/roles/intent_clarification.md).

The Intent Engineer understands the request, clarifies the desired outcome, and prepares a structured handover to the appropriate specialist.

For an existing activity, continue from its approved handover and current engineering state. Do not repeat intent clarification unnecessarily.

Each specialist follows its own responsibilities and the relevant Sajelly engineering guidance.

When a question remains unclear or conflicting after checking available sources,
all roles follow the [Engineering Questions Guide](ai_assistant/guides/engineering_questions.md).
The answer comes from the responsible role and its authoritative artifact, not the questions table.

## Collaboration

The human engineer owns direction, decisions, and approval.

Agents contribute through focused, reviewable changes. Respect the requested scope and review boundaries. Do not publish or merge without authorization.

Human and agent contributors follow the same [review process](ai_assistant/guides/reviewing.md).
Read it before authoring or reviewing a changeset. It owns the shared feedback,
correction, reply, resolution, and rereview loop.

Before creating or updating a Sajelly PR, read the [PR description guide](ai_assistant/guides/pr_description_guide.md).
Use its exact headings and verify the published GitHub description against the
guide before reporting completion.

**The priority is shipping Sajelly, not expanding the engineering workflow itself.**
