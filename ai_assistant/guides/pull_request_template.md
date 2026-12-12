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

*Report actual results for the current revision. Group all expected CI jobs by status, give each group its count, and link each job directly. If a job does not exist yet, link the run or workflow. Explain skipped or cancelled checks under Pending; never count them as passed.*

**CI:** *N of M checks passed · link to live checks · revision*

<details>
<summary>⚪ Pending (N)</summary>

- *Job name and link*

</details>

<details>
<summary>🔵 Running (N)</summary>

- *Job name and link*

</details>

<details>
<summary>🟢 Passed (N)</summary>

- *Job name and link*

</details>

<details>
<summary>🔴 Failed (N)</summary>

<details>
<summary>Job name: short failure description</summary>

*Link to the failed CI job.*

**Finding:** *What failed, or what is not yet known.*

**Evidence:** *Link to the supporting report or log.*

**Next action:** *What to investigate or correct.*

</details>

</details>

*Keep all four groups, including zero counts. Repeat the inner details for each failed job. Report other verification results and gaps separately, with evidence or reasons.*
