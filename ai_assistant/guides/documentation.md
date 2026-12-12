# Engineering Documentation — Ownership and Loose Coupling

**This guide applies to every engineering role and artifact.**

## Describe what the artifact owns

An engineering artifact describes its own responsibilities, contracts, constraints and guarantees. It must not depend unnecessarily on the internal mechanics of its consumers.

Apply the same principle to documentation as to software: a provider defines what it provides, not how a particular caller uses it. A requirement describes expected behavior, not its implementation. An architecture describes the system or component, not how the receiving engineer performs their work. **A role should know its contribution, not how its consumers perform their work.** Define the responsibilities and interfaces needed for collaboration; leave work sequencing to workflows and the receiving role's internal process to its own charter.

Reference other artifacts through their defined boundaries. Do not copy their authoritative definitions. Document actual dependencies and interaction contracts when they are necessary to understand the system.

## Separate system knowledge from engineering collaboration

Project documentation describes the system. It explains its structure, behavior, contracts, constraints and lasting technical rationale. Write it so it remains useful independently of the activity that produced it.

Do not put PR review or approval status, delivery-slice plans, agent instructions, role handovers, conversation history or temporary review findings into project documentation or source-code comments. Git and the PR establish whether a proposed change has been integrated; do not add a transient review status to the artifact itself. Do not claim implementation or verification that has not occurred.

Zorba's roles, guides and workflows are guidance, not history. State each rule so it holds on its own, and tell an example as a self-contained case; do not cite PRs, commits, review comments or CI runs, which tie the guidance to one project's past. That history belongs in Git and the relevant PR or verification record.

Engineering activity artifacts communicate the work across roles. Follow the [Handover Template](../roles/template_handover.md) for role handovers. Engineering-process instructions belong in their owning role, guide or workflow.

## Document code as a contract

Documentation is a contract, not commentary. Code tells the story of the business system's behavior: names say what each thing means where it is used, boundaries keep every abstraction in its own language, knowledge belongs to its owner, and simplicity does not mean less meaning.

**Contracts live once, in the code.** A component's modules, classes and public APIs carry its contracts in their documentation. The component's low-level design in `<component>/docs/design/` gives the higher view (responsibilities, collaboration and diagrams) and links down to that code instead of repeating it.
- **Designer:** defines the physical structure and contracts in the low-level design.
- **Realization Engineer:** realizes production contracts, executable tests and behavior without changing agreed contracts or expectations.
- **Tester:** specifies and verifies observable behavior through those contracts.

**Document every public API, even one with a one-line body:**
- **What it does:** one sentence, in domain language.
- **`Args`, `Returns` and `Raises`:** every parameter, every result and every error it can produce. A failure belongs under `Raises`, never in the description of what it returns.
- **Guarantees:** the guarantees and constraints that hold for every caller, never how one particular caller uses it.
- **Module docstrings:** a module docstring explains the module's responsibility. Mention transport, framework or other implementation details only when they are essential to that responsibility.

**Document meaning, constraints and guarantees.** Do not repeat information already expressed by names, types, signatures or code. Reference the owning definition instead. Give non-obvious calculations a name that explains the resulting value's purpose; use a short comment to explain the underlying relationship when the calculation alone does not communicate it.

```python
# Yes: stays true when a language is added.
# The languages and currencies Sajelly supports. To support another, add it here.
Language = Literal["ar-EG"]

# No: wrong as soon as a language is added.
# The first release supports Egyptian Arabic and Egyptian pounds.
Language = Literal["ar-EG"]
```

```python
async def correct(self, audio: AudioInput, current: Note) -> Interpretation:
    """Interpret a spoken correction to an existing note.

    Args:
        audio: Spoken correction.
        current: Note to which the correction refers.

    Returns:
        Proposed changes or a clarification question.

    Raises:
        AudioModelError: If a valid reply cannot be produced.
    """
```

**Prefer composition.** Build specialized capabilities from shared operations rather than combining different responsibilities into one function controlled by flags and optional arguments.

For example, a media test-data generator mixed audio and video generation in one function, with branches for track setup and encoding. Separate audio and video generators can reuse container creation, frame generation and encoding. Each reads as a short sequence of operations that realizes its own purpose.

Each principle is a question the author asks before review and the reviewer asks during it:

| Principle | Review question |
| --- | --- |
| **Domain language** | Does the name communicate its meaning at the point of use, without additional context, in the terms of the business the software serves? |
| **Consistent naming** | Does a name follow the convention for its kind, so the reader recognizes the kind at a glance? |
| **Semantic documentation** | Does the documentation describe meaning, guarantees and constraints? |
| **Abstraction independence** | Does this component unnecessarily know about its consumers, or expose implementations where its callers need only an interface? |
| **Knowledge ownership** | Is knowledge maintained and controlled by its rightful owner? |
| **Single source of truth** | Is each fact stated once, with every other use derived from it rather than repeated as a literal? |
| **Intent-oriented interfaces** | Can the caller express what it wants without knowing how it is achieved? |
| **Simplicity** | Can we remove words or dependencies without losing meaning? |

For example, a field called `name` leaves the reader asking "whose name?"; `customer_name` does not. Models carry the same domain knowledge, in the [product definition](../../docs/product_definition.md)'s terms: a table called `proposal` leaves the reader asking "a proposal of what?", while `sale` names the customer's purchase the business owner records. An injected dependency called `Model` leaves the reader asking "which model, and where does it come from?"; `AudioModelDep` says both, following the project's convention for injected dependencies. A provider that returns `FakeAudioModel | OpenAIAudioModel` tells its callers which implementations exist; returning the `AudioModel` interface keeps that knowledge behind the boundary. A comment saying a type "is used by the upload route" describes a consumer; "WAV audio with signed 16-bit PCM encoding, mono, at 24 kHz" describes the type itself. A comment that repeats the values or steps of the code beside it adds nothing and goes stale when the code changes; it should say what the code cannot, such as why, or which guarantee the code keeps.

A fact repeated as a literal breaks silently when its source changes. An audio frame built with `layout="mono"` beside a stream set to `"mono"`, or `bytes(2 * count)` beside the sample format `"s16"`, states each fact twice. Name the fact once and derive every other use from it: the frame takes `stream.layout`, and the byte size comes from the format.

## Keep agent knowledge in the workspace

The Zorba workspace (`ai_assistant/`) is where human and agent engineers work together and improve it for those who come next. An agent's private memory and a contributor's home configuration, such as `~/.claude/`, are not reviewed and other engineers cannot see them. They also stay behind when Zorba is hosted in another environment.

- **Treat private memory as an inbox.** When an agent learns a lasting lesson, such as a contributor's correction or a working habit that proved useful, it proposes the lesson to the owning role, guide or workflow in a PR. It moves a fact that holds for only one machine or one contributor to the git-ignored `ai_assistant/user_config.md`. It removes the memory entry once the PR is merged or declined, or once the fact has moved.
- **Point agent entry files to the project's Zorba entry.** A project has one entry, `ZORBA.md`, that holds its agent guidance and coordinates Zorba's agents for that project. Each tool's entry file (`AGENTS.md` for Codex and other agents, `CLAUDE.md` for Claude Code) only imports or links it and holds no rules. An entry file can stop a tool from reading other instruction files, as a `CLAUDE.md` does in Claude Code, so `ZORBA.md` links every repository contract that applies.
- **Link from the home folder into the workspace.** A contributor who wants workspace content available across their machine links it from their home configuration. Shared artifacts stay valid in every environment: never commit a link or a path that points into a home folder. On Windows, link a folder with a directory junction (`mklink /J`), which needs no administrator rights.

## Name review activity folders

Place a review activity under `ai_assistant/activities/review/<contribution-branch-name>/`, using the descriptive part of the branch name after its activity prefix. Record the full reviewed and contribution branch references, and their PR links when available, in the activity's `intent.md` metadata. The folder identifies the contribution carrying the review work, not the original branch being reviewed. Keep related role handovers in that same activity folder.

## Name frontend activity artifacts

An activity folder can hold work for both the backend and the frontend. Start the name of every artifact produced for the frontend with `frontend-`, for example `frontend-design.md`. Unprefixed artifacts in the activity are shared by the activity or belong to the backend.

## Examples

| Artifact | Describe | Avoid |
| --- | --- | --- |
| Requirements | Expected system behavior and acceptance conditions | Components or implementation choices |
| Component architecture | Responsibilities, dependencies, interactions and state ownership | Instructions to the Designer or delivery-slice commentary |
| Interface and code comments | Inputs, outputs, guarantees and relevant invariants | Unnecessary caller-specific assumptions or review history |
| Activity handoff | See the [Handover Template](../roles/template_handover.md) | Repeating another artifact's knowledge |

For example, instead of "The receiving designer defines the schemas and reviews the proposed architectural decisions before implementation", link the architectural decisions directly: "Architectural decisions are indexed in [the ADR index]."

## Review check

Before handing over or reviewing an artifact, ask:

- Does it describe its own subject and responsibilities?
- Are dependencies explicit through their contracts rather than their internal mechanics?
- If a consumer changes without changing the shared contract, would this artifact still be valid?
- Does lasting technical knowledge live in its authoritative location, with collaboration context kept in the engineering workspace?
- Does code carry its contracts as [documented public APIs](#document-code-as-a-contract), with the design linking down to them?
- Does every frontend artifact in an activity folder start with `frontend-`?
- Does every lasting lesson live in the workspace, not only in an agent's private memory or a home configuration?

If not, remove unnecessary coupling or move the information to its owning artifact. Keep necessary technical context and rationale; loose coupling is not a reason to omit real dependencies.
