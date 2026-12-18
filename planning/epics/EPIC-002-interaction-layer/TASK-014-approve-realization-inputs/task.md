# TASK-014 — Approve realization inputs

[Intent](../intent.md) · [Product](product.md) · [Analysis](analysis.md) · [Architecture](architecture.md) · [Experiment](experiments/README.md)

## Metadata

| Field | Value |
|---|---|
| **ID** | `TASK-014` |
| **Type** | `docs` |
| **Status** | `done` |
| **Epic** | `EPIC-002` — [Interaction Layer](../README.md) |
| **Feature** | `None` (the slice is not decomposed into features) |
| **Dependencies** | `None` |
| **Owner** | Contributor; Zorba drafts the intent; the System Analyst adds the requirement |

## Purpose

**Why is this task needed?**

Realization starts only from approved inputs ([realization workflow](https://github.com/HUMANIAM/Zorba/blob/main/workflow/README.md#-how-we-work)). Two of those inputs are not yet approved:

- The [intent](../intent.md) still awaits review and predates the approved [product scope](product.md).
- The [architecture](architecture.md) is still proposed.

In addition, the review-only Confirm has no acceptance condition yet ([analysis](analysis.md#remaining-requirement-work-and-handoff)).

## Scope

**In scope**
- Reconcile `intent.md` with the approved product scope, then record the Contributor's approval.
- Add the review-only Confirm acceptance condition to its owning requirement without weakening DRAFT-005.
- Answer whether the response reports an `issues` list for DRAFT-002.
- Complete the architecture review and update its status and open items.

**Out of scope**
- Design, contracts, tests or code (TASK-015 onwards).
- Changing the approved product scope.

## Acceptance Criteria

- [x] **AC-1: the intent matches the approved product scope**
  - **Given** the approved [product scope](product.md)
  - **When** a reader opens `intent.md`
  - **Then** it describes:
    - recording with Pause, Resume and Send
    - Restart only after a confirmation
    - Play and Replay only when the user taps them
    - correction by voice only
    - Confirm as an acknowledgement that saves nothing
  - **And** it contains no excluded behavior: manual or typed editing, saving, login, one button that both records and sends
  - **And** the Contributor's approval is recorded in its PR.
- [x] **AC-2: Confirm has an acceptance condition**
  - **Given** the Product Engineer's decision on the review-only Confirm
  - **When** a reader opens the owning requirement
  - **Then** it states: **Given** a reviewed note, **when** the user taps Confirm, **then** «تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.» is shown, nothing is saved, and the user returns to ready.
  - **And** DRAFT-005's persistence contract is unchanged.
- [x] **AC-3: the `issues` question is answered**
  - **Given** the open question on reporting issues (DRAFT-002)
  - **When** the System Analyst answers it
  - **Then** the answer is in the owning requirement or the [analysis](analysis.md)
  - **And** it is copied into the [epic's open questions](../README.md#-open-questions).
- [x] **AC-4: the architecture is reviewed**
  - **Given** the reviewed [architecture](architecture.md)
  - **When** a reader opens it
  - **Then** its status shows the review outcome
  - **And** its open items no longer list the intent or the Confirm condition, or each remaining item names its owner.

## Impact & Traceability

- **Requirements:** DRAFT-002 and DRAFT-005 ([drafts](../../../../docs/requirements/drafts.md)); VOICE-005 and VOICE-007 ([voice interaction](../../../../docs/requirements/voice_interaction.md)); ENTRY-004 ([product definition](../../../../docs/product_definition.md)).
- **Affected artifacts:**
  - `intent.md`, `analysis.md` and `architecture.md` in the interaction-layer activity
  - the owning requirement file
- **Design references:** not needed.
- **Risks / compatibility considerations:** the intent's current text conflicts with the product scope. Settle every conflict toward the approved scope and list it in the intent's clarification table.

## Verification Plan

- **Tests:** not applicable; this task changes documentation only.
- **Other evidence:**
  - each acceptance criterion checked against the merged text, with links
  - relative links resolve
  - every PR body matches the [PR guide](https://github.com/HUMANIAM/Sajelly/blob/89f51e89e5d61f18731cf546e97aca37ba52953e/ai_assistant/guides/pr_description_guide.md)

## Definition of Done

- [x] AC-1 to AC-4 are met in the merged text.
- [x] Each change is in the artifact that owns it. Intent, requirement and architecture review are separate PRs, unless the Contributor combines them into one coherent outcome.
- [x] Every PR is linked under Delivery and in the [epic's task table](../README.md#-tasks).
- [x] Commits and PRs reference `TASK-014`.
- [x] Zorba's second review and the Contributor's review are complete. Every finding is answered and every PR is merged.
- [x] The task status is `done`, and TASK-015 is unblocked.

## Delivery

- **PRs:**
  - Intent reconciliation: [#101](https://github.com/HUMANIAM/Sajelly/commit/a50c84753f3663e693b5cddbc92ed46469eb32a6). The Contributor approved the intent on 2026-11-28.
  - Confirm acceptance condition and the `issues` answer: [#102](https://github.com/HUMANIAM/Sajelly/commit/4cc93bfe1e31732d096991fe0549404c940e2ac1). Both are in [VOICE-007](../../../../docs/requirements/voice_interaction.md#voice-007--spoken-review-and-feedback); `drafts.md` is unchanged.
  - Architecture review: [#103](https://github.com/HUMANIAM/Sajelly/commit/47b14532d38a465519570825dd6b7efee322684d). The review found no architectural change and routes three design items to TASK-015. The Contributor signed off the architecture on 2026-11-30 ([PR conversation](https://github.com/HUMANIAM/Sajelly/commit/47b14532d38a465519570825dd6b7efee322684d)).
- **Verification evidence:** documentation only. Each PR records its link checks and a passing `sajelly-backend-ci` run: #102, #103.
- **Notes / decisions:** Your review of #102 moved the slice exclusion out of VOICE-007 and into the analysis, and added review-cycle logging and the Role line to the [PR guide](https://github.com/HUMANIAM/Sajelly/blob/89f51e89e5d61f18731cf546e97aca37ba52953e/ai_assistant/guides/pr_description_guide.md). Done on 2026-11-30.
