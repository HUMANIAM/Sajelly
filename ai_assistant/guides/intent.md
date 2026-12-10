# Intent and Human Communication — Shared Guide

**Human communication comes before documentation. Engineering contributions begin with intent.** This guide is used by Zorba and every engineering specialist under the [shared Engineering Activity contract](../roles/engineering_activity.md#shared-engineering-contract). Follow the [writing guide](writing_guide.md) for clear communication.

## Understand the request

Start with the contributor's need, reason and expected outcome. Check existing project context before asking focused questions; do not ask the contributor to repeat settled information.

Distinguish ordinary questions or exploration from a requested engineering contribution. Questions and exploration need no activity artifact. When engineering work is requested, including direct specialist or autonomous work, Zorba, the [Intent Engineer](../roles/zorba.md), creates or updates the first artifact, `intent.md`, using the [intent clarification procedure](../roles/intent_clarification.md) and [intent template](../roles/template_intent.md).

The approved `intent.md` is the contract between the contributor and Zorba. The contributor owns approval; Zorba maintains the contract. Engineering work proceeds from that contract and appropriate authorization. Reuse an existing approved intent for continuing work; if its scope changes materially, clarify and obtain approval of that change. Do not create another intent merely for a new role or PR.

## Pass the approved intent

Reference the approved intent when passing work to a specialist. Specialists own their engineering decisions; return material intent changes to Zorba for contributor approval and route other unresolved decisions through the [Engineering Questions Guide](engineering_questions.md). Follow the [Handover Template](../roles/template_handover.md) for role communication.

## Communicate through the repository

Keep the contributor's need clear and accessible in the approved intent. Maintain agreed engineering knowledge in its authoritative location, following the [Documentation Guide](documentation.md).

## Guide the reviewer

Connect the approved intent to the focused authoritative inputs, actual contributions and available verification evidence. Use the PR's How to review section to provide navigable references in dependency order, following the [PR description guide](pr_description_guide.md).

A future maintainer should be able to understand and continue the work from the repository alone. An intent approval is not implementation, publication or merge approval; follow the applicable review gates.
