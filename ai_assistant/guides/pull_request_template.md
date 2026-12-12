## 🤝 Contribution

👤 **Author:** *Contributor name*

🤖 **Zorba Agent:** *Name (Engineering role), with role link*

⚙️ **Assistant:** *ChatGPT, Claude Code, Codex, etc.*

## 🎯 Why

*Explain the problem, why the change is needed and what it achieves.*

**Intent:** *Link the agreed intent, or say if no separate intent exists.*

## 📦 Changeset

*Show what changed and why. Use one row per engineering artifact, not per file.*

| Engineering artifact | Change |
| --- | --- |
| *Artifact name and link* | 🟢 Introduced / 🟡 Updated / 🔴 Removed: *Purpose of the change* |

### 🧭 How to review

*Walk the reviewer through the contribution. Link each artifact in reading order and say what to look at and assess.*

1. *First artifact, link and what to assess.*
2. *Next artifact, link and what to assess.*

**Assumptions:** *Decisions made without explicit agreement that the reviewer should validate.*

**Depends On:** *Link prerequisite PRs, or write "none".*

## ✅ Verification

*Show evidence for the current revision. Report actual results, not expected passes. Replace these examples with the applicable checks; remove unused entries.*

**CI:** *Link the run for this revision.* · *Passed count of total checks passed* · *Failed count failed, if any*

- ✅ *Passed job name and link*
- ⏳ *Pending job name and link, or reason no run exists*
- ⏭️ *Skipped or unperformed check and reason*

<details>
<summary>❌ Failed job name: short failure</summary>

**Finding:** *What failed and why, if known.*

**Evidence:** *Link the failed CI job or report.*

**Next action:** *What needs investigation or correction.*

<details>
<summary>Technical details (when useful)</summary>

*Relevant output or evidence needed to understand the failure.*

</details>

</details>

*List each passed job separately. Use one expandable section per failed job, with optional nested details. Include other verification evidence when applicable. Never count failed, pending, skipped, missing or cancelled checks as passed.*
