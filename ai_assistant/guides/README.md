# Sajelly engineering guides

These guides describe how the contributor and agents work together on Sajelly.
They cover clarifying work, delivering focused changes, verifying results, and
preparing changes for engineering review. The same approach supports features,
bug fixes, refactoring, quality setup, infrastructure, and documentation.

## How we work

- **Clarify the activity.** Establish the need, scope, expected outcome, and completion conditions using the [Engineering Activity contract](../roles/engineering_activity.md).
- **Problem before solution.** State the concrete problem, the promise that must
  hold, and what would demonstrate it. Separate independent concerns and solve
  one at a time. If the solution starts growing, return to the original need
  rather than adding another workaround.
- **Reuse before implementation.** Keep domain policy under project ownership
  and delegate generic mechanisms to established tools or libraries. Check what
  existing dependencies can already do before adding a dependency or writing a
  parser, protocol, algorithm or framework. Prefer the language and standard
  library when they solve the problem clearly. Code is a maintenance liability;
  dependencies also carry costs. Own new generic code or add a dependency only
  when the need justifies it, and explain the tradeoff.
- **Agree on the next step.** Identify the responsible contributor and the decisions or prerequisites needed to begin. Choose the depth of analysis and design that fits the activity.
- **Deliver small changes.** Keep each PR focused on a clear outcome, with understandable commits and visible dependencies when several PRs are needed.
- **Verify and review.** Follow [the contribution loop](../contribution/README.md#-the-loop): ask for review, answer every finding, then fold and merge. Make evidence and gaps clear.

### One phase per review

Intent, analysis, architecture, low-level design, and implementation are separate
work packages. Keep their review requests separate and obtain agreement from the
responsible reviewer before moving to the next package. These rules apply to
the contributor and all agents.

Each review has one coherent outcome that a reviewer can follow end to end, with
one or two responsibilities. Coherence, not a file count, sets the boundary;
many changed files is a signal to check that the change is still one outcome.
Split work into smaller review slices when needed rather than expanding the
review. Notice improvements while working: include closely related corrections in the current contribution; record unrelated improvements as separate focused activities. Split implementation into small PRs with clear
responsibilities that deliver the agreed requirements and architecture.
For work spanning several PRs, create branches in dependency order and publish
each finished slice as a draft PR before continuing with the next slice in the
agreed package. Target an unmerged parent's branch and state the dependency so
each review remains focused. Publishing a slice does not approve the next package.

Keep execution planning in the delivered epic under
[`product-backlog/epics/`](../../product-backlog/epics/), when that planning is
requested. All contributors must use PlantUML sources for class and sequence
diagrams. Only the architect may author custom SVG for more advanced
architectural diagrams; generated SVG exports from PlantUML remain allowed.
Choose views for understanding and readability rather than a fixed diagram count.
Documentation reviews need content and link checks, not a separate verification
report unless requested. Record review decisions in the PR and update authoritative artifacts when decisions change engineering knowledge.

Keep reusable guidance here, with one authoritative guide per subject. Use the
[Handover Template](../roles/template_handover.md) for role handovers and Git/PRs for change and review history. Dedicated verification reports follow their own contract. [Sajelly's engineering workflow](../../ZORBA.md) defines the
project boundaries and points to these guides.

![Feature-based development with the V-model: connect requirements and design to unit, component, integration, and system verification](wow.png)

## Find the guide for your work

| Work | Guide |
| --- | --- |
| Start from what the owner wants | [Intent](../roles/intent_clarification.md) |
| Explain a change clearly | [Writing guide](writing_guide.md) |
| Communicate a role's contribution | [Handover Template](../roles/template_handover.md) |
| Set up development, testing, build and delivery infrastructure | [DevOps guide](devops.md) |
| Run checks and review GitHub gate results | [Sajelly quality gates](quality_gates.md) |
| Track changes and record commits | [Git](../contribution/git.md) |
| Publish and communicate on GitHub | [GitHub](../contribution/github.md) |
| Specify and assess system requirements | [Requirements Engineering](requirements.md) |
| Assess a changeset, including self-review | [Zorba Reviewer](../roles/reviewer.md) |
| Work together on a change, from review to merge | [Contribution](../contribution/README.md) |
| Structure and review low-level design | [Designer](../roles/design.md) |
| Route unclear or conflicting decisions | [Engineering questions](engineering_questions.md) |

Use the written commit guide's activity names and `Task:` footer. The image's
commit and PR examples illustrate traceability; they do not introduce a second
naming convention. Follow [Sajelly's engineering workflow](../../ZORBA.md)
and its [contribution guides](../contribution/README.md).

## Plan verification alongside the work

Use the V-model mapping when an activity involves requirements or design.

| Define and decompose | Corresponding verification evidence |
| --- | --- |
| Product intent and system requirements | System acceptance against the user outcome |
| Subsystem responsibilities and contracts | Integration checks between the real subsystems |
| Component behavior | Component checks for that responsibility and its failures |
| Classes, interfaces, and detailed design | Focused unit checks for the implemented behavior |

Plan the matching evidence when defining each level; record results only after
executing it. Each implementation slice carries its own relevant checks. Final
system acceptance closes the cross-feature path and does not replace earlier
verification. Evidence names the requirement, checked revision, environment,
steps or command, result, and any limitation.
