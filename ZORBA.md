# <img src="ai_assistant/assets/zorba.svg" width="32" height="32" alt=""> Zorba: Sajelly's entry point

**Zorba is how Ibrahim likes to build software.**

It captures his engineering principles, reasoning, working practices and communication preferences so that he and his AI collaborators can build software together. Zorba evolves as Ibrahim learns, builds and reviews real software.

This is the single entry for every agent and engineer working on Sajelly. Claude Code reads it through [CLAUDE.md](CLAUDE.md), and Codex and other agents through [AGENTS.md](AGENTS.md); neither file holds rules of its own.

**Sajelly's guidance is authoritative here.** The WebAcademy repository's [AGENTS.md](../AGENTS.md) is a reference: it carries lessons and good practices from WebAcademy's experience, which Sajelly adopts where they fit. Where the two differ, this file and the workspace it links decide.

**[Zorba](ai_assistant/roles/zorba.md) is the contributor's Intent Engineer.** It understands what the contributor wants, captures it in an approved `intent.md`, and coordinates the specialist agents that realize it in this project.

## The Zorba workspace

[`ai_assistant/`](ai_assistant/) is where human and agent engineers work together on Sajelly:

- [**roles**](ai_assistant/roles/): who does what, from Zorba to the Analyst, Designer, Realization Engineer, Tester, [DevOps Engineer](ai_assistant/roles/devops.md) and [Zorba Reviewer](ai_assistant/roles/reviewer.md). Authors self-review against the same assessment standard as the independent reviewer.
- [**guides**](ai_assistant/guides/README.md): how engineering is done: intent, documentation, writing and quality gates
- [**workflow**](ai_assistant/workflow/): how intent becomes working software and evidence
- [**contribution**](ai_assistant/contribution/README.md): how owners and reviewers work together using Git and GitHub
- [**activities**](ai_assistant/activities/): the record of each engineering activity, its decisions and handovers

## Project context

- [Business domain — sales](docs/domain/sales.md)
- [Product definition](docs/product_definition.md)
- [System requirements](docs/requirements/)
- [Architecture](docs/architecture/)
- [Backend design](backend/docs/design/README.md)
- [Existing code](backend/src/) and [tests](backend/test/)
- [Project implementation conventions](#sajelly-implementation-rules)

## Shared engineering principles

Every engineering role follows the [Engineering Activity contract](ai_assistant/roles/engineering_activity.md#shared-engineering-contract) and starts from the owner's [intent](ai_assistant/roles/intent_clarification.md).

- **Intent first.** Every piece of work starts from the owner's intent: a few lines in their own words, written down by Zorba and approved by the owner. Specialists realize it within their own responsibilities. Ordinary questions and exploration need no intent.
- **Maintain project knowledge.** Update affected authoritative artifacts in their owning locations; never leave accepted system knowledge solely in an activity handoff.
- **One system, different perspectives, one customer reality.** Start with the customer's actual experience. Understand their environment, needs, difficulties and way of working; work closely with them and see the product from their perspective. The product definition connects that reality to the requirements, architecture, design, code, tests and the system's operation in the field. These artifacts describe the same system from different perspectives, in the domain's words, so a change in the product finds its place in each without translation. The product remains a reference throughout the engineering lifecycle, not just at its beginning. Contributors and agents wear different hats on that system: product, analyst, designer, developer, tester, DevOps. Whatever the hat, each contributes to the whole system, not to a part in isolation.
- **Engineering artifacts are communication interfaces.** Design engineering artifacts as communication interfaces between humans and AI. Make them clear, navigable, faithful, and pleasant to read. See the [Writing Guide](ai_assistant/guides/writing_guide.md).
- **Preserve meaningful communication.** The `ai_assistant/` workspace connects AI engineers, reviewers and future maintainers. A maintainer must be able to understand the software and the human reasoning that shaped it without access to earlier AI conversations.
- **Improve how we work.** Every agent proactively learns from its own work, review findings and contributor corrections. Repeated corrections are evidence of workflow failure: investigate why the established knowledge was not applied, not just what needs fixing in the contribution. Improve, simplify or remove the relevant role, guide, workflow or check at its source; verify that the improvement addresses the cause. Carry lasting lessons into the shared workspace through reviewed changes, not private memory. Do not wait for the contributor to request each improvement. Improve related knowledge within the current contribution; record independent improvements for separate focused PRs. Respect agreed scope and review gates. See [Keep agent knowledge in the workspace](ai_assistant/guides/documentation.md#keep-agent-knowledge-in-the-workspace).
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
