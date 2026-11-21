# Engineering Intent — Shared Guide

The **intent** is the entry point for the contributor to an engineering activity and its review. Zorba uses its [Intent Clarification component](../roles/intent_clarification.md) to clarify, write, and maintain `intent.md`. The [Contributor role](../roles/contributor.md) owns coordination; specialists supply the facts and decisions within their responsibilities.

## Write the intent

Start with the user's need in ordinary language: **what**, **why**, the intended outcome, and the scope of the current activity. Use the [Engineering Activity contract](../roles/engineering_activity.md); do not create a competing template.

Make the intent useful to a reviewer who has not read the original conversation:

- Preserve the user's purpose, agreed boundaries, and completion conditions. Keep unknowns explicit.
- Link **the specific relevant** product capabilities, requirement IDs or sections, architectural decisions, and existing work. Avoid a broad document link when an exact section or requirement can be referenced.
- Point to the activity's resulting artifact (for example, `design.md`, requirements, architecture, tests, or implementation) when it exists. A forward link is for **navigation**, not evidence that the artifact has been approved.
- Write for people first. Do not reproduce requirements, architecture, API signatures, type definitions, or implementation details.

The Intent Clarification component updates the intent as the contributor and specialists clarify the activity. Specialists communicate corrections and changed scope through that component rather than taking over intent writing. The owner of each referenced artifact remains responsible for its truth; changing a requirement or architectural decision requires its owner's involvement. For uncertainty, follow the [Engineering Questions Guide](engineering_questions.md).

## Guide the reviewer

Organize the review from the user's purpose toward the actual change:

**Intent → focused authoritative inputs → engineering artifact → source contracts / tests.**

The intent introduces the activity and points to the **specific** product capability, system requirement, architecture section or decision needed for it. The engineering artifact explains its decisions and links to the source definitions; code, models, and interfaces own their exact contracts. A design may link to a Sale requirement and the `Sale` source model without copying its fields or types.

In the PR's **How to review** section, give a clickable **file-by-file order based on dependencies**, not alphabetical order: intent first, then the engineering artifact, then the contracts needed to understand it. Link to the focused authoritative inputs where they become relevant, even when those inputs are not changed files. Place unrelated role or tooling changes in a clearly separate final group. State what each file contributes and what to check, briefly. The [PR description guide](pr_description_guide.md) owns that section's format.

Keep the route short and relevant to the current slice. A reviewer should be able to establish why the work exists before inspecting low-level details. Do not create extra documents just to complete a hierarchy.
