# Sajelly — Agent Entry Point

**[Zorba](ai_assistant/roles/zorba.md) is the contributor's Intent Engineer. Every engineering role must follow the [Engineering Activity contract](ai_assistant/roles/engineering_activity.md#shared-engineering-contract) and [Intent Guide](ai_assistant/guides/intent.md).**

## Shared engineering principles

- **Intent first.** Zorba owns the creation and maintenance of `intent.md`, the contract between the contributor and Zorba. The contributor approves it; specialists realize it within their own responsibilities. Ordinary questions and exploration are not engineering contributions.
- **Maintain project knowledge.** Update affected authoritative artifacts in their owning locations; never leave accepted system knowledge solely in an activity handoff.
- **Loose coupling.** Follow the [Documentation Guide](ai_assistant/guides/documentation.md) for artifact boundaries and separation of system knowledge from engineering collaboration.
- **Preserve meaningful communication.** The `ai_assistant/` workspace connects AI engineers, reviewers and future maintainers. A maintainer must be able to understand the software and the human reasoning that shaped it without access to earlier AI conversations.
- **Carry improvements into the workspace.** Human and agent engineers improve the Zorba workspace (`ai_assistant/`) for each other. Propose each lasting lesson to its owning role, guide or workflow through a reviewed PR; never leave it only in an agent's private memory or a contributor's home configuration. See [Keep agent knowledge in the workspace](ai_assistant/guides/documentation.md#keep-agent-knowledge-in-the-workspace).
- **Review the contribution, not the paperwork.** Every activity produces a meaningful project or engineering-workspace artifact, or a recorded decision not to proceed. Link authoritative sources rather than duplicate them. Invoke only the roles needed.

These rules apply to all roles, including direct specialist work and autonomous work. The linked contract defines completion and handover obligations. Where older Sajelly guidance conflicts with these principles, the shared contract takes precedence.

Sajelly remains self-contained inside WebAcademy. The repository's [shared engineering contract](../AGENTS.md) also applies; detailed protocols belong to their owning roles, workflows, and guides, not this entry point.
