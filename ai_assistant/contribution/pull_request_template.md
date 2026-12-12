## 🤝 Contribution

👤 **Author:** *Contributor name*

<img src="https://github.com/HUMANIAM/WebAcademy/blob/main/Sajelly/ai_assistant/assets/zorba.svg?raw=true" width="20" height="20" alt="🧭"> **Zorba:** *Name and responsibility, linked to the role*

⚙️ **Assistant:** *Name, linked to its documentation (ChatGPT, Codex, Claude Code, etc.)*

## 🎯 Why

*Explain the need in a few words.*

**Intent:** *Link the agreed intent.*

**Handover:** *Link the contributing role's activity handover, or explain its absence.*

## 📦 What

*Describe the contribution in one or two sentences.*

### 🧭 Review guidance

**Start here:** *Link to assumptions and open questions in the intent or relevant handover, when present. Resolve questions that block review.*

**Depends On:** *Link prerequisite PRs, or write "none".*

*Provide a semantic index of the contribution: one row per capability, AI assistant artifacts first, then project artifacts. Order capabilities and their files top-down so the reviewer can navigate freely. State the path root for each type. In each Change cell, put the type, one short description, and each linked relative file path on separate lines. Use literal HTML line breaks within a single Markdown table row. Cover the actual changeset; use the previous revision for removed files. Do not duplicate this index in introductory file comments.*

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| *Intent* | **🤖 AI assistant**<br>*Capture the agreed intent and open questions.*<br><br>🟢 [activities/feature/example/intent.md](LINK_TO_FILE) |
| *Software capability* | **📁 Project**<br>*Describe what the capability does.*<br><br>🟡 [source/service.py](LINK_TO_FILE)<br>🟢 [tests/test_service.py](LINK_TO_FILE) |

## 🔍 Self-review

*State what the owner assessed, what was verified, findings and remaining gaps. Link evidence. Self-review is not independent approval.*

## 🚦 CI status

*Summarize the current revision's CI gates in one sentence.*

### 📊 Report

[Live checks](LINK_TO_PR_CHECKS) · `<revision>`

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

*Keep all four groups, including zero counts. Link each expected job directly, or its run/workflow if unavailable. Explain skipped or cancelled jobs under Pending; never count them as passed. Repeat the inner details for each failed job.*
