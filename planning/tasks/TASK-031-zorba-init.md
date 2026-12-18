# TASK-031 — Initialize Zorba

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-12 |
| 🚦 Status | 🔎 In review |
| 🎯 Epic | None (standalone engineering task) |
| 🔗 Depends on | None |
| 📦 PR | [#180](https://github.com/HUMANIAM/Sajelly/commit/45a75c3fdfab7cdf03dbc0656b84cd848ee3360f) |

## 🎯 Outcome

A contributor can initialize Zorba in any project using `zorba init`, with the current working directory as the default or `-p` / `--project` to select another directory.

The generated `ZORBA.md` connects engineering and project knowledge and maps each applicable role to its physical project artifacts. Specialists know where to work without duplicating engineering instructions or imposing a directory structure.

[Intent](https://github.com/HUMANIAM/Zorba/blob/main/activities/feature/zorba-init/intent.md) · [Initialization skill](https://github.com/HUMANIAM/Zorba/blob/main/skills/zorba-init/SKILL.md) · [Registration template](https://github.com/HUMANIAM/Zorba/blob/main/skills/zorba-init/templates/ZORBA.md) · [Sajelly registration](../../ZORBA.md)

## ✅ Definition of Done

- [x] Document the command, both project options and the default directory.
- [x] Provide a reusable template and generate the Sajelly registration with valid role-to-artifact links.
- [x] Restore the colored bridge diagram in the template and Sajelly registration; preserve the role mapping.
- [x] Define the shared review summary and use it in the PR handover and tracker.
- [x] Rename the project planning directory to `planning/`, preserving tasks and epics and updating references.
- [ ] Verify a fresh agent invocation with the default directory and an explicit project directory, missing knowledge reported as a gap, and unchanged repeat initialization. Only the target registration file may be created or updated.
- [x] Intent and task agreed.
- [ ] Expected outcome delivered and verified.
- [x] Self-review completed.
- [ ] [Contribution guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md) passed.
- [ ] Review findings resolved.
- [x] Contribution accepted by the contributor (changes reviewed).

Contributor approved the delivered changes on 2026-12-12 at [`6d4e9f7`](https://github.com/HUMANIAM/Sajelly/commit/6d4e9f770af4728666fc7266a094de00cdbf259d). The contributor subsequently requested renaming the planning directory. Verification and integration remain open.
