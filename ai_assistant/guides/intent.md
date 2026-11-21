# Engineering Intent — Shared Guide

The **intent** is the human-readable entry point to an engineering activity and its review. Any responsible engineer may write or update `intent.md`. The Intent Engineer helps clarify and route a new request; it does not have to own every activity's intent.

## Write the intent

Start with the user's need in ordinary language: **what**, **why**, the intended outcome, and the scope of the current activity. Use the [Engineering Activity contract](../roles/engineering_activity.md); do not create a competing template.

Make the intent useful to a reviewer who has not read the original conversation:

- Preserve the user's purpose, agreed boundaries, and completion conditions. Keep unknowns explicit.
- Link **the specific relevant** product capabilities, requirement IDs or sections, architectural decisions, and existing work. Avoid a broad document link when an exact section or requirement can be referenced.
- Point to the activity's resulting artifact (for example, `design.md`, requirements, architecture, tests, or implementation) when it exists. A forward link is for **navigation**, not evidence that the artifact has been approved.
- Write for people first. Do not reproduce requirements, architecture, API signatures, type definitions, or implementation details.

The responsible engineer maintains the intent as the activity is clarified. The owner of each referenced artifact remains responsible for its truth; changing a requirement or architectural decision requires its owner's involvement. For uncertainty, follow the [Engineering Questions Guide](engineering_questions.md).

## Guide the reviewer

Organize the review from the user's purpose toward the actual change:

**Intent → focused authoritative inputs → engineering artifact → source contracts / tests.**

The intent introduces the activity. The engineering artifact explains its decisions and links to the exact definitions. Code, models, and interfaces own their concrete contracts. Link between these levels rather than duplicating information. The PR description should give this order with clickable links; see the [PR description guide](pr_description_guide.md).

Keep the route short and relevant to the current slice. A reviewer should be able to establish why the work exists before inspecting low-level details. Do not create extra documents just to complete a hierarchy.
