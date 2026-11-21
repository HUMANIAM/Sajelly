# Notebook Import — planning anchor

Current work: `TASK-002-resolve-import-readiness` and
`TASK-003-design-notebook-import`. Date: 2026-11-06.
Status: Phase 2 readiness decisions; detailed design is split into dependent review slices.
Branch: `TASK-003-design-notebook-import`.
Readiness PR: [#12](https://github.com/HUMANIAM/WebAcademy/pull/12).
Planning PR: [#11](https://github.com/HUMANIAM/WebAcademy/pull/11).
Parent: [Sajelly import PR #10](https://github.com/HUMANIAM/WebAcademy/pull/10).

## Clarified problem

Deliver Notebook Import through the planned dependent PRs, preserving its product
and architecture boundaries. Planning is submitted. The engineer then instructed
implementation and explicitly approved the minimal foundation and reviewer-only
import confirmation in the [decision record](decisions.md). Separate contributor review
between design and implementation, and approval before merge, still apply.

## Sources and current state

The [epic](../../../product-backlog/epics/EPIC-001-notebook-import/README.md)
indexes the exact supplied sources. Source baseline: parent commit
`8c232cea9fdb5978073740f03664ba0ec2771624`. Legacy `EP-05` is mapped to the
existing directory ID `EPIC-001`; its original feature file described epic-wide
scope and is now narrowed into the first of three feature records.

The user's description treats product/requirements/architecture as existing
approved knowledge. Preserve their content as authoritative for this task while
retaining their current document status labels. No new approval is inferred.

Sajelly still has no implementation. The now-authorized runtime/access and
customer/ledger foundation will be delivered as explicit prerequisite PRs;
sample/provider evidence remains a separate acceptance gate described in
[tasks](../../../product-backlog/epics/EPIC-001-notebook-import/tasks.md).

## Scope and constraints

In this PR: the two approved scope/confirmation decisions and the revised
foundation tasks, requirements clarification and review-slice dependency plan.
Typed contracts, diagrams and verification allocation are separate dependent PRs.

Out of scope in this PR: detailed contracts/diagrams, runtime code, test code,
deployment, merges, and unrelated cleanup.
No product capability or architecture decision is silently redesigned.

Resolved contributor decisions: minimal import foundation is included; authorized
per-entry reviewer confirmation suffices without spoken confirmation for imports.
The dependent design slices introduce typed interfaces, diagrams and
access/state/transaction contracts; see the [review plan](execution-plan.md). Sample-derived formats, provider evaluation and measured
targets remain open acceptance gates; no real-photo quality result is claimed.

## Phase tracker and sign-off

| Phase | State | Exit evidence |
| --- | --- | --- |
| Planning proposal | Submitted in PR #11, initial agent review complete | Tasks, feature criteria, dependency graph, traceability, review report |
| Authorization to continue | Engineer instructed implementation and answered scope/confirmation questions in chat | Exact answers in decisions.md; no GitHub approval or merge is inferred |
| Analysis/LLD | Readiness in PR #12; component contracts and verification in dependent slices | Each slice receives independent review and contributor design review before implementation |
| Implementation | Not started | After design approval and real prerequisites: small PRs with tests and updated class/source links |
| Runtime verification/QA | Not started | Requirement-labelled test evidence, Android E2E, durable state checks, reviewer closure |
| Delivery complete | Not achieved | All required PRs contributor approved and merged; graph resolved |

Engineer direction to continue: recorded from chat. Contributor design review and lead
implementation-readiness sign-off remain pending. No exact feature-ready sign-off
or PR approval is fabricated; the design PR must be reviewed before code begins.

## Artifact map

- [Epic and feature records](../../../product-backlog/epics/EPIC-001-notebook-import/README.md)
- [Tasks and prerequisites](../../../product-backlog/epics/EPIC-001-notebook-import/tasks.md)
- [Requirement/verification traceability](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md)
- [Planning contract](feature-contract.md)
- [Approved decisions and remaining gates](decisions.md)
- Low-level design — introduced by the dependent design slices
- Design verification allocation — introduced by the dependent design slices
- Independent design review — introduced by the dependent design slices
- Design validation evidence — introduced by the dependent design slices
- Layer owner briefs — introduced by the dependent design slices
- [System impact and reuse](system-impact-analysis.md)
- [PR dependency graph and execution](execution-plan.md)
- [Planning verification](verification-report.md)
- [Initial independent review](review.md)

## Engineer: raw problem definition

The quoted request below records the original input. References to another
project’s workflow in that input are historical, not current dependencies.
Current work follows [Sajelly’s own workflow](../../../AGENTS.md).

The original request is preserved verbatim below. The later instruction also
authorizes sub-agents to speed execution without sacrificing functional or
nonfunctional requirements.

```text
# Task: Notebook Import — End-to-End Feature Delivery

## Objective

Take the existing **Notebook Import Epic** through the WEB Academy engineering workflow:

**Feature Planning → Low-Level Design → Implementation → Verification**

Deliver the work through small, focused, dependent pull requests, allowing contributor review at each stage.

## Existing Knowledge

Before starting:

- Read the repository's `contribution/` guides and follow its established engineering conventions.
- Read the approved product definition, requirements, and architecture.
- Reuse existing WEB Academy patterns, tools, templates, and agent workflows.
- Do not rediscover or redesign approved work without a concrete reason.

## Phase 1 — Feature Planning (First Task)

Derive the features and implementation tasks from the existing Epic.

Each work item must have an ID, name, description, acceptance criteria, Definition of Done, and relevant dependencies.

Produce a **PR dependency graph** showing the intended order of design, implementation, and verification changes.

Create a dedicated branch and submit the feature plan as the first PR.

## Phase 2 — Low-Level Design

After the planning review:

- Design classes, interfaces, responsibilities, and relationships.
- Create class and sequence diagrams.
- Preserve the boundaries established by the high-level architecture.
- Connect design elements to their requirements.
- Identify intended source-code locations.

Submit the low-level design in a separate PR depending on the approved planning work.

## Phase 3 — Implementation & Verification

Implement the planned tasks using small, focused PRs.

Maintain bidirectional traceability:

- Requirements ↔ verification tests.
- Class diagrams ↔ actual source-code classes.
- Tasks ↔ commits ↔ PRs.
- Architecture ↔ affected components.

Class diagrams must contain clickable repository links to actual class definitions once implemented. Do not present planned source locations as existing code.

Tests must reference the requirement IDs they verify. Do not claim verification without test evidence.

## PR Delivery Rules

Every PR must:

1. Have a focused scope.
2. Follow the contribution guides for branch and commit naming.
3. Reference its task ID and affected requirements.
4. Declare its parent/dependent PRs.
5. Explain why the change exists, what changed, and its impact.
6. Include relevant verification evidence.
7. Receive an initial agent review before contributor review.

Maintain a clear dependency graph of all PRs. Use stacked PRs when appropriate; document additional dependencies explicitly.

Do not merge without contributor approval.

## Definition of Done

The feature is complete when:

- All planned tasks have been delivered and reviewed.
- The PR dependency graph is resolved.
- Requirements, design, code, and tests are traceable.
- The end-to-end feature has been verified against its acceptance criteria.
- All required PRs have been approved and merged.

**Start now with Phase 1: Feature Planning. Submit the planning PR before proceeding to low-level design or implementation.**
```
