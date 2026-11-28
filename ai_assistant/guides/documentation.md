# Engineering Documentation — Ownership and Loose Coupling

**This guide applies to every engineering role and artifact.**

## Describe what the artifact owns

An engineering artifact describes its own responsibilities, contracts, constraints and guarantees. It must not depend unnecessarily on the internal mechanics of its consumers.

Apply the same principle to documentation as to software: a provider defines what it provides, not how a particular caller uses it. A requirement describes expected behavior, not its implementation. An architecture describes the system or component, not how the receiving engineer performs their work.

Reference other artifacts through their defined boundaries. Do not copy their authoritative definitions. Document actual dependencies and interaction contracts when they are necessary to understand the system.

## Separate system knowledge from engineering collaboration

Project documentation describes the system. It explains its structure, behavior, contracts, constraints and lasting technical rationale. Write it so it remains useful independently of the activity that produced it.

Do not put PR review or approval status, delivery-slice plans, agent instructions, role handovers, conversation history or temporary review findings into project documentation or source-code comments. Git and the PR establish whether a proposed change has been integrated; do not add a transient review status to the artifact itself. Do not claim implementation or verification that has not occurred.

The engineering activity is the persistent communication channel between contributors, agents, reviewers and future maintainers. Preserve the relevant intent, scope, reasoning, review decisions, unresolved questions and evidence there, linking to the authoritative project artifacts. Engineering-process instructions belong in their owning role, guide or workflow.

## Name frontend activity artifacts

An activity folder can hold work for both the backend and the frontend. Start the name of every artifact produced for the frontend with `frontend-`, for example `frontend-design.md`. Unprefixed artifacts in the activity are shared by the activity or belong to the backend.

## Examples

| Artifact | Describe | Avoid |
| --- | --- | --- |
| Requirements | Expected system behavior and acceptance conditions | Components or implementation choices |
| Component architecture | Responsibilities, dependencies, interactions and state ownership | Instructions to the Designer or delivery-slice commentary |
| Interface and code comments | Inputs, outputs, guarantees and relevant invariants | Unnecessary caller-specific assumptions or review history |
| Activity handoff | Why the work matters, decisions, evidence, open questions and next action | Repeating authoritative definitions |

For example, instead of "The receiving designer defines the schemas and reviews the proposed architectural decisions before implementation", link the architectural decisions directly: "Architectural decisions are indexed in [the ADR index]."

## Review check

Before handing over or reviewing an artifact, ask:

- Does it describe its own subject and responsibilities?
- Are dependencies explicit through their contracts rather than their internal mechanics?
- If a consumer changes without changing the shared contract, would this artifact still be valid?
- Does lasting technical knowledge live in its authoritative location, with collaboration context kept in the engineering workspace?
- Does every frontend artifact in an activity folder start with `frontend-`?

If not, remove unnecessary coupling or move the information to its owning artifact. Keep necessary technical context and rationale; loose coupling is not a reason to omit real dependencies.
