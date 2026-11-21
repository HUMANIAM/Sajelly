# Sajelly — Agent Entry Point

## Mission

Sajelly is a people-first application that helps individuals and small businesses manage customer records through simple, natural interactions.

**Our goal is to deliver a useful, reliable product, one working slice at a time, with contributor ownership and review.**

## Independence

Sajelly is a self-contained application inside the Web Academy repository.

- All Sajelly code, configuration, tests, dependencies, and engineering guidance belong inside `Sajelly/`.
- Web Academy may serve as an engineering reference, but Sajelly must not depend on its code, tooling, or instructions.
- Keep engineering guidance local, reusable, and understandable without access to other projects.

## Engineering Entry Point

When working with the contributor, read the [user configuration](ai_assistant/user_config.md)
at the start of the session. Use it as collaboration context and follow their
current request to understand whether they are contributing from a technical,
non-technical, or combined perspective.

For a new user request, begin with the [Intent Engineer](ai_assistant/roles/intent_clarification.md) to clarify and route the activity. [Product analysis](ai_assistant/roles/product.md) is a separate responsibility for discovering and maintaining agreed product needs.

For an existing activity, continue with its responsible engineer and current engineering state. Do not repeat intent clarification unnecessarily.

The responsible engineer writes or maintains the activity intent following the [shared Intent Guide](ai_assistant/guides/intent.md). For reviewers, intent is the starting point for the contributor: it links to the specific authoritative inputs and the resulting engineering artifact, which in turn links to source contracts and verification. Reference the owners of facts; do not duplicate their definitions.

Each specialist follows its own responsibilities and the relevant Sajelly engineering guidance.

When realizing approved requirements and architecture, **Zorba must follow the [Realization workflow protocol](ai_assistant/workflow/realization/README.md)**. Its sequence defines specialist handovers, separate PR review gates, and Contributor approval; unresolved questions follow the Engineering Questions Guide.

When a question remains unclear or conflicting after checking available sources,
all roles follow the [Engineering Questions Guide](ai_assistant/guides/engineering_questions.md).
The answer comes from the responsible role and its authoritative artifact, not the questions table.

## Collaboration

The contributor owns direction, decisions, and approval.

Agents contribute through focused, reviewable changes. Respect the requested scope and review boundaries. Do not publish or merge without authorization.

The contributor and agents follow the same [review process](ai_assistant/guides/reviewing.md).
Read it before authoring or reviewing a changeset. It owns the shared feedback,
correction, reply, resolution, and rereview loop.

Before creating or updating a Sajelly PR, read the [PR description guide](ai_assistant/guides/pr_description_guide.md).
Use its exact headings and verify the published GitHub description against the
guide before reporting completion.

**The priority is shipping Sajelly, not expanding the engineering workflow itself.** Hopefully 🙂 🤷
