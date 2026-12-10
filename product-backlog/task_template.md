# TASK-XXX — <Task name>

## Metadata

| Field | Value |
|---|---|
| **ID** | `TASK-XXX` |
| **Type** | `feature` / `fix` / `refactor` / `docs` / `test` / `chore` |
| **Status** | ⚪ `planned` / 🟡 `in-progress` / 🔎 `in-review` / ✅ `done` |
| **Phase** | Planning / Design / Execution / Other |
| **Creation date** | YYYY-MM-DD |
| **Epic** | `EPIC-XXX` — [Epic name](<relative-link>) |
| **Feature** | `FEAT-XXX` — [Feature name](<relative-link>) |
| **Dependencies** | Task IDs or `None` |
| **Owner** | <Contributor> |

## Purpose

**Why is this task needed?**

<Describe the problem or desired outcome in 1–3 sentences.>

## Progress

| Activity | Status | Artifact / evidence |
|---|---|---|
| <Activity> | ✅ Completed / ➡️ In progress / ⚪ Planned / 🔎 In review | <Link when available> |

> Keep progress current as work advances. A completed activity is not a completed task: the Definition of Done remains the completion gate. Use only the activities needed for the task.

## Scope

**In scope**
- <One focused change this task will deliver>

**Out of scope**
- <What this task will intentionally not do>

## Acceptance Criteria

> Define the observable outcome of this task, agreed before the work is delivered. Use Given/When/Then where useful; link authoritative system acceptance conditions instead of duplicating them. The author and reviewer assess the same criteria.

- [ ] **AC-1:**
  - **Given** <initial state or context>
  - **When** <action or input>
  - **Then** <expected observable result>
- [ ] **AC-2:** <Additional observable criterion, if needed>

## Impact & Traceability

- **Requirements:** `REQ-XXX` or `None` — <links>
- **Affected components / interfaces:** <known components, or `To determine`>
- **Design references:** <architecture, class, sequence diagrams, or `Not needed`>
- **Risks / compatibility considerations:** <likely impact, or `None identified`>

## Verification Plan

- **Tests:** <unit / integration / system tests that demonstrate acceptance criteria>
- **Other evidence:** <manual check, screenshot, log, or `Not needed`>

## Definition of Done

- [ ] Acceptance criteria are met.
- [ ] Applicable verification checks are completed and evidence is recorded. Runtime changes have relevant passing tests; documentation-only changes have appropriate content and link checks.
- [ ] The affected artifacts satisfy the applicable engineering guides and conventions.
- [ ] The author self-reviews the actual changeset against the [shared review standard](../ai_assistant/roles/reviewer.md) before presenting it.
- [ ] Relevant requirements and design references are updated, if affected.
- [ ] Changes are submitted in a small, descriptive PR linked to this task.
- [ ] Commits follow the repository convention and reference `TASK-XXX`.
- [ ] Independent review applies the same task contract and engineering standards; blocking findings are resolved and accepted gaps are recorded. The Contributor approves and merges the PR.

## Delivery

- **PR:** <link when created>
- **Verification evidence:** <test run / CI link when available>
- **Notes / decisions:** <brief rationale for non-obvious tradeoffs, if any>
