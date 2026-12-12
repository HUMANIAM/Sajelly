# TASK-031 — Initialize Zorba

| | |
|---|---|
| 👤 Contributor | Ibrahim |
| 📅 Created | 2026-12-12 |
| 🚦 Status | 🔎 In review |
| 🎯 Epic | None (standalone engineering task) |
| 🔗 Depends on | None |
| 📦 PR | [#180](https://github.com/HUMANIAM/WebAcademy/pull/180) |

## 🎯 Outcome

A contributor can initialize Zorba in any project using `zorba init`, with the current working directory as the default or `-p` / `--project` to select another directory.

The generated `ZORBA.md` connects engineering and project knowledge and maps each applicable role to its physical project artifacts. Specialists know where to work without duplicating engineering instructions or imposing a directory structure.

[Intent](../../ai_assistant/activities/feature/zorba-init/intent.md) · [Initialization skill](../../ai_assistant/skills/zorba-init/SKILL.md) · [Registration template](../../ai_assistant/skills/zorba-init/templates/ZORBA.md) · [Sajelly registration](../../ZORBA.md)

## ✅ Definition of Done

- [x] Document the command, both project options and the default directory.
- [x] Provide a reusable template and generate the Sajelly registration with valid role-to-artifact links.
- [x] Restore the colored bridge diagram in the template and Sajelly registration; preserve the role mapping.
- [x] Define the shared review summary and use it in the PR handover and tracker.
- [ ] Verify a fresh agent invocation with the default directory and an explicit project directory, missing knowledge reported as a gap, and unchanged repeat initialization. Only the target registration file may be created or updated.
- [ ] Intent and task agreed.
- [ ] Expected outcome delivered and verified.
- [x] Self-review completed.
- [ ] [Contribution guide](../../ai_assistant/contribution/README.md) followed.
- [ ] Applicable [quality gates](../../ai_assistant/guides/quality_gates.md) passed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
