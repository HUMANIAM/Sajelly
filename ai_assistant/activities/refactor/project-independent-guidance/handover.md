# 🤝 Handover

## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)<br>
<img src="../../../assets/zorba.svg" width="20" height="20" alt="🧭"> **Zorba:** [Engineering activity](../../../roles/engineering_activity.md)<br>
⚙️ **Assistant:** [Codex](https://openai.com/codex/)

## 🎯 Why

Use Zorba with another project while keeping Sajelly's own guidance independent.

**Intent:** [Decouple Zorba and Sajelly](intent.md)

## 📦 What

**Task:** [Logical decoupling and the three-PR work package](task.md)

| Capability | Change |
|---|---|
| 📁 Bridge | 🟡 Start at [ZORBA.md](../../../../ZORBA.md). It connects Sajelly’s own guidance and formats to Zorba’s roles. |
| 🧭 Zorba | 🟡 [Initialization](../../../skills/zorba-init/SKILL.md) registers the project’s choices. The [entry point](../../../README.md#start-here) and [roles](../../../roles/engineering_activity.md) follow them. 🔴 The old workflow image is removed. Its [verification mapping](../../../guides/README.md#plan-verification-alongside-the-work) remains. |
| 📁 Sajelly | 🟡 The [task template](../../../../planning/templates/task.md) and [design index](../../../../backend/docs/design/README.md) use Sajelly’s [quality gates](../../../../README.md#quality-gates). The [product definition](../../../../docs/product_definition.md#customer-entry) points to the epic for scope. |

**Reviewer focus:** Could you replace Zorba without rewriting Sajelly’s project rules, or use Zorba with different project paths?

**Depends on:** none.

## ✅ Definition of Done

- [x] [Contribution guide](../../../contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/WebAcademy/blob/97baaa6ea6aed3f9f0b4423a7bb842f61bf1ddda/Sajelly/ai_assistant/guides/quality_gates.md) passed.
- [x] Handover clear and reviewable.
- [x] Intent and task agreed.
- [x] Reusable Zorba guidance resolves without the Sajelly project tree.
- [x] Sajelly's current guidance and task template use project knowledge or the registration bridge.
- [x] Project layouts and templates are registered choices; Zorba formats remain optional defaults.
- [x] Existing activity records stay in place; planning templates and migration remain later work.
- [x] Expected outcome delivered and verified.
- [x] Self-review completed.
- [x] Review findings resolved.
- [x] Contribution accepted.

## 🚦 Quality gates

The registration matched the template. All bridge links resolved with Sajelly isolated from its parent repository. A second project used different paths and a custom task template. Sajelly’s project rules and eight common task checks remained usable without the package. The task and handover checklists matched.

This was a static link and content check. Existing activity records and historical references remain in place. See the PR for CI on the published revision.

## 🔗 Review

[PR #192](https://github.com/HUMANIAM/WebAcademy/pull/192) · [Self-review and prior assessment](https://github.com/HUMANIAM/WebAcademy/pull/192#issuecomment-7678881349). Ibrahim [approved the bridge correction](review.md) on 2026-12-14 at [`dde0b6e`](https://github.com/HUMANIAM/WebAcademy/commit/dde0b6e8168da342f60bf25c05d65aa195fc5906). CI remains unverified.

Sign-off: [Codex](https://openai.com/codex/) (Zorba, Engineering activity)
