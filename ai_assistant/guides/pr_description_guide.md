# 📄 PR descriptions

A PR description walks the reviewer through your change: why it exists, what
changed, how to review it and what proves it works. Copy the template, fill it
in, and delete what you don't use.

| Part | What it says |
|---|---|
| [📋 Template](#-template) | What to copy into the PR |
| [💡 Filling it in](#-filling-it-in) | One rule per part |
| [💬 File comments](#-file-comments) | One short comment per changed file |
| [🔄 Keeping it current](#-keeping-it-current) | What to update after each push |

## 📋 Template

```markdown
👤 **Contributor:** <name>

📅 **Date:** <YYYY-MM-DD>

🤖 **Agent:** [Zorba](https://github.com/HUMANIAM/WebAcademy/tree/main/Sajelly/ai_assistant)

🎭 **Role:** [<role>](<role link>)

⚙️ **Assistant:** <Claude Code, ChatGPT or Codex>

## 🎯 Why

<The need, and how this change meets it.>

**Intent:** [<intent title>](<intent link>)

## 📦 Changeset

| Engineering artifact | Change |
|---|---|
| [<artifact>](<link>) | 🟢 Introduced / 🟡 Updated / 🔴 Removed: <short purpose> |

### 🧭 How to review

1. [<first artifact>](<link>): <the question to answer>
2. [<next artifact>](<link>): <the question to answer>

**Assumptions:** <what you assumed that the reviewer should check>

Depends On: none

## ✅ Verification

- ✅ [<check that passed>](<evidence link>)
- ⏭️ <check not run>: <why>
- ✅ CI: [run](<run link>), <passed> of <total> jobs passed

<details>
<summary>❌ <failed job>: <short failure></summary>

<What failed.> [Job log](<job link>)

</details>

## 👥 Review status

- ✅ Author self-review
- 🔁 **Round 1, <reviewer>, <date>:** [findings](<link>), fixed in [<fix commit>](<link>)
- ➡️ <what the PR waits for now>
- ⚪ Fold: [approved → folded](<compare link>) shows no file changes
- ⚪ Merge
```

## 💡 Filling it in

- **Title:** the headline of the PR's main commit.
- **Branch:** `<activity>/<component>/<short-name>`, such as
  `doc/zorba/simplify-review-guides`.
- **Links:** pin them to the head commit (`blob/<hash>/…`), so the reviewer
  reads what you pushed.
- **Intent:** link the approved intent. If there's none, say so.
- **Changeset:** one row per artifact the reviewer should open, not one per
  file.
- **How to review:** the order to read in, each with the question to answer.
- **Depends On:** the PR this one builds on, or `none`.
- **Verification:** only checks that ran, each with its evidence. A check that
  didn't run gets ⏭️ and the reason. Failures stay visible.

## 💬 File comments

Give each changed file one short comment: an icon, then what changed. If a
change is mechanical, say so.

> 🔗 Mechanical: the link to a removed Git section now points to 🧭 compare.

## 🔄 Keeping it current

After each push, update ✅ Verification and 👥 Review status, and pin the links
to the new head. Then read the description back on GitHub and check it against
the template.
