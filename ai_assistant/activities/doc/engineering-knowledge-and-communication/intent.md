# Preserve engineering knowledge and communication

**Author:** Contributor (HUMANIAM)  
**Category:** `doc`  
**Date:** 2026-11-27

## Intent

The contributor wants Zorba's engineering artifacts to preserve both the software knowledge and the meaningful human reasoning behind its development. The repository should enable him, other engineers and future AI agents to understand, review, maintain and extend the project without relying on previous AI conversations.

A future maintainer should be able to understand not only the software but also the human reasoning that shaped it. The contributor is the first future maintainer. The `ai_assistant/` workspace is a persistent communication channel between AI engineers, reviewers and future maintainers.

## Scope

**In:**
- Make intent the first artifact for every engineering contribution.
- Ensure every role maintains authoritative knowledge in its owning project or engineering-process artifact and preserves useful context for review and future maintenance.
- Make these responsibilities clear across Zorba's roles, workflows and review process.
- Apply the principle to the existing interaction-layer architecture activity ([PR #78](https://github.com/HUMANIAM/Sajelly/commit/bbe8f5bb12b8f3d56beea0d596aecc1127f296fb)).

**Out:**
- Ordinary questions and exploratory conversations that do not request an engineering contribution.
- New orchestration frameworks, automatic documentation generation and mass migration of historical activities.

## Completion conditions

- The contributor can return to the repository without the original conversation and understand the intent, decisions, rationale, scope, verification evidence and next work.
- Reviewers can find the authoritative project artifacts and see how the contribution changes them.
- All engineering roles follow the same principles without requiring duplicate documents or unnecessary work.
- The contributor can review each focused change before it is integrated.

## Clarification questions

| Question | Contributor's answer |
| --- | --- |
| What is the purpose of the AI assistant workspace? | A rich communication channel between the AI agent, the reviewer and future maintainer; first of all for the contributor himself. |
| Where does lasting architecture knowledge belong? | In project documentation under `docs/architecture/`; the activity artifact guides the next engineer and preserves the context. |
| Does this apply only to architecture? | No. It is a general rule for all roles, and intent is the first engineering artifact. |

## Review

**Status:** Approved  
**Contributor decision:** Approved to apply the presented intent and plan on 2026-11-27: "apply en ik wil review zijn". The contributor retains review authority over the resulting changes; no merge approval is implied.
