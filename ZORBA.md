# Zorba — Sajelly's entry point

This is the single entry for every agent and engineer working on Sajelly. Claude Code reads it through [CLAUDE.md](CLAUDE.md), and Codex and other agents through [AGENTS.md](AGENTS.md); neither file holds rules of its own.

**Sajelly's guidance is authoritative here.** The WebAcademy repository's [AGENTS.md](../AGENTS.md) is a reference: it carries lessons and good practices from WebAcademy's experience, which Sajelly adopts where they fit. Where the two differ, this file and the workspace it links decide.

**[Zorba](ai_assistant/roles/zorba.md) is the contributor's Intent Engineer.** It understands what the contributor wants, captures it in an approved `intent.md`, and coordinates the specialist agents that realize it in this project. Zorba's purpose is an AI assistant shaped to the contributor's way of working, so working with AI brings less friction; this workspace records that way of working for every human and agent engineer.

## The Zorba workspace

[`ai_assistant/`](ai_assistant/) is where human and agent engineers work together on Sajelly:

- [**roles**](ai_assistant/roles/): who does what, from Zorba to the Analyst, Designer, Implementer, Tester, [DevOps Engineer](ai_assistant/roles/devops.md) and [Zorba Reviewer](ai_assistant/roles/reviewer.md). Authors self-review against the same assessment standard as the independent reviewer.
- [**guides**](ai_assistant/guides/README.md): how engineering is done: intent, documentation, writing, commits, PRs, reviews and quality gates
- [**workflow**](ai_assistant/workflow/): how a contribution moves from intent to merged pull requests
- [**activities**](ai_assistant/activities/): the record of each engineering activity, its decisions and handovers

## Shared engineering principles

Every engineering role follows the [Engineering Activity contract](ai_assistant/roles/engineering_activity.md#shared-engineering-contract) and the [Intent Guide](ai_assistant/guides/intent.md).

- **Intent first.** Zorba owns the creation and maintenance of `intent.md`, the contract between the contributor and Zorba. The contributor approves it; specialists realize it within their own responsibilities. Ordinary questions and exploration are not engineering contributions.
- **Maintain project knowledge.** Update affected authoritative artifacts in their owning locations; never leave accepted system knowledge solely in an activity handoff.
- **Clear boundaries, explicit contracts.** Build from cohesive parts that are loosely coupled. Each part has one responsibility and a contract that states what it promises, in its own terms, and it knows nothing of who uses it: infrastructure offers capabilities, and the application decides when, why and under which product rules to use them. When delegating enforcement of a constraint, the application expresses it in domain terms; the provider owns its physical representation and enforcement. A change in domain policy should not require a change in the underlying mechanism. A contract never leaks the technology behind it, so replacing a library changes one part, not every caller. A media module, for example, decodes a recording to the audio format its caller requests; it knows neither why the caller needs it nor the product's rules, and its callers know nothing of the library it uses. This holds for every artifact, not only code: a requirement states one contract, a module has one responsibility, a test verifies one promise, and a document owns one kind of knowledge ([Documentation Guide](ai_assistant/guides/documentation.md)).
- **One system, different perspectives, one customer reality.** Start with the customer's actual experience. Understand their environment, needs, difficulties and way of working; work closely with them and see the product from their perspective. The product definition connects that reality to the requirements, architecture, design, code, tests and the system's operation in the field. These artifacts describe the same system from different perspectives, in the domain's words, so a change in the product finds its place in each without translation. The product remains a reference throughout the engineering lifecycle, not just at its beginning. Contributors and agents wear different hats on that system: product, analyst, designer, developer, tester, DevOps. Whatever the hat, each contributes to the whole system, not to a part in isolation.
- **Preserve meaningful communication.** The `ai_assistant/` workspace connects AI engineers, reviewers and future maintainers. A maintainer must be able to understand the software and the human reasoning that shaped it without access to earlier AI conversations.
- **Carry improvements into the workspace.** Human and agent engineers improve the Zorba workspace for each other. Propose each lasting lesson to its owning role, guide or workflow through a reviewed PR; never leave it only in an agent's private memory or a contributor's home configuration. See [Keep agent knowledge in the workspace](ai_assistant/guides/documentation.md#keep-agent-knowledge-in-the-workspace).
- **Review the contribution, not the paperwork.** Every activity produces a meaningful project or engineering-workspace artifact, or a recorded decision not to proceed. Link authoritative sources rather than duplicate them. Invoke only the roles needed.

These rules apply to all roles, including direct specialist work and autonomous work. The linked contract defines completion and handover obligations. Where older Sajelly guidance conflicts with these principles, the shared contract takes precedence. Sajelly remains self-contained inside WebAcademy; detailed protocols belong to their owning roles, workflows and guides, not this entry point.

## Sajelly implementation rules

Rules specific to this project. Zorba's general engineering practices live in the [guides](ai_assistant/guides/README.md).

### Persistence models

- **SQLModel first.** Declare tables and their fields with SQLModel, as the WebAcademy backend does in its `model.py` files.
- **SQLAlchemy only for what SQLModel lacks.** SQLModel is a layer over SQLAlchemy. Use SQLAlchemy directly only for a capability SQLModel does not offer, such as a check constraint, and only in the model that needs it.

### FastAPI routes

- **Name what a route receives by its kind.** An `Annotated` alias for an injected dependency ends in `Dep`, such as `AudioModelDep`. One for a form-bound request ends in `Form`, such as `SaleDraftForm`. A function that provides a dependency is named `get_` and what it provides, such as `get_audio_model`.
- **Provide the interface.** A dependency provider returns the interface its consumers depend on, such as `AudioModel`, never one of its implementations or a union of them.
