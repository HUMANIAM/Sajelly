---
name: zorba-init
description: Register a software project with Zorba using zorba init.
---

# 🧭 Initialize Zorba

## Command

`zorba init [-p | --project <directory>]`

Use the current working directory when the project argument is omitted. Resolve relative paths from that directory. If the working directory is unavailable, ask for the target instead of guessing.

## Workflow

1. Inspect the target project's physical structure and engineering artifacts.
2. Locate its project entry point and the engineering entry point of the Zorba knowledge containing this skill.
3. Map each role to the project’s existing artifacts, including source, tests and configuration. Register the project’s plans, activity records and chosen templates. Preserve its layout and any formats the owner has adopted.
4. Link only the target project and Zorba. Keep parent repository policies out of the registration. For hosted checks, link the project’s own guidance.
5. Fill the [registration template](templates/ZORBA.md), including the diagram and contribution links, and write `ZORBA.md` at the project root. Resolve links from that root. Keep the diagram's knowledge paths consistent with the registered entry points. Escape path and name values for Markdown and Mermaid where needed.

Reuse the existing registration if it is correct. Update it when paths change; preserve unrelated contributor instructions. Report missing knowledge as a gap instead of inventing files or paths.

Only create or update the registration file in the target project. Do not copy engineering knowledge, change agent entry files or implement project features.

## Definition of Done

- Both knowledge entry points are registered.
- The registration identifies the project’s workspaces and selected templates or reports what is missing.
- Each applicable role can locate its project artifacts; missing knowledge is explicit.
- Every link resolves within the project or the selected Zorba installation.
- Repeating initialization with unchanged inputs leaves the registration unchanged.
