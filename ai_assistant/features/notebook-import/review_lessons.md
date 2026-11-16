# Notebook Import — review lessons

## LLD-001 — design artifacts must be readable at review width

Recorded: 2026-11-15. Task: `TASK-003-design-notebook-import`.

**Finding.** The engineer's screenshot showed one dense class diagram with tiny
labels and a transparent background. Its 24 classes, long notes and crossing
relationships made the image difficult to review at document width.

**Missed check.** We checked Mermaid parsing/rendering and design coverage, but
did not adequately verify the image as the engineer would read it. A valid
diagram file did not establish a usable low-level design artifact.

**Resolution.** Commit
[`7f84663`](https://github.com/HUMANIAM/WebAcademy/commit/7f84663aa4426e633b6f7f979e367288af46fd35)
in [design PR #12](https://github.com/HUMANIAM/WebAcademy/pull/12) introduced a
selective overview, five responsibility views, an [index](diagrams/README.md),
opaque white image backgrounds and readable native text. All 24 full class
definitions and 32 exact relationships were preserved. Boundary references point
to their owning views; long notes moved to captions.

**Evidence.** The [validation follow-up](design-validation.md#class-diagram-readability-follow-up--2026-11-15)
records Mermaid 11.17.2 rendering and inspection of 12 light/dark previews at an
850-pixel document width. An [independent agent review](https://github.com/HUMANIAM/WebAcademy/pull/12#pullrequestreview-5912265697)
checked the images, preservation and links with no blocking finding. These are
presentation checks, not verification of implemented application behavior.

**Carry-forward.** The reusable structure and review checks are promoted into
the [shared design artifact convention](../../../../ai_assistant/conventions/design-artifacts.md),
required from root `AGENTS.md` for every repository project. Use that convention
for future designs rather than relying on this conversation or copying this
incident's exact number of views. Review authors and independent reviewers must
inspect the actual exported artifact at normal reading width before handoff.

## LLD-002 — review one design decision at a time

The engineer's [review](https://github.com/HUMANIAM/WebAcademy/pull/12#pullrequestreview-5912285794)
identified a second problem: PR #12 accumulated 42 files covering scope decisions,
contracts, diagrams, verification planning and shared workflow guidance. Generic
file comments described Mermaid mechanics instead of explaining the component's
contribution to Notebook Import. Repeated "planned" labels did not substitute
for typed contracts or requirement/architecture traceability.

The correction separates readiness, identity/access, photo extraction, candidate
review/ledger confirmation, verification handoff and shared guidance into focused
dependent PRs. Design-only Python DTOs/interfaces provide real typed definitions
for diagram links; they contain no application workflow implementation. Domain
file comments explain authorization, untrusted proposals, source provenance and
ledger-owned writes, with requirement IDs and architecture sections. The design
index states implementation status once. The shared convention above carries
these review-structure and handoff lessons into later projects.
