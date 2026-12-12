# 📄 PR descriptions

A PR description walks the reviewer through your change: why it exists, what
changed, how to review it and what proves it works. Copy the template, fill it
in, and delete what you don't use.

| Part | What it says |
|---|---|
| [📋 Template](#-template) | What to copy into the PR |
| [💡 Filling it in](#-filling-it-in) | One rule per part |
| [📎 File notes](#-file-notes) | One short note per changed file |
| [🔄 Keeping it current](#-keeping-it-current) | What to update after each push |

## 📋 Template

Use the [pull request template](pull_request_template.md).

## 💡 Filling it in

- **Title:** the headline of the PR's main commit.
- **Branch:** `<activity>/<component>/<short-name>`, such as
  `doc/zorba/simplify-review-guides`.
- **Tags:** 🎯 milestone: the epic, such as `EPIC-002`; 🏷️ labels: one per kind
  of change, such as `documentation` or `feature`; 👤 assignee: the owner.
- **Links:** pin them to the head commit (`blob/<hash>/…`), so the reviewer
  reads what you pushed.
- **Intent:** link the approved intent. If there's none, say so.
- **Changeset:** one row per artifact the reviewer should open, not one per
  file.
- **How to review:** the order to read in, each with the question to answer.
- **Depends On:** the PR this one builds on, or `none`.
- **Verification:** only checks that ran, each with its evidence. A check that
  didn't run gets ⏭️ and the reason. Failures stay visible.

## 📎 File notes

Give each changed file one short note, pinned to the top of the file in the
PR's "Files changed" tab. GitHub calls it a file comment. Start with an icon,
then say how the change serves the PR. If a change is mechanical, say so.

> 🔗 Mechanical: the link to a removed Git section now points to 🧭 compare.

## 🔄 Keeping it current

After each push, update ✅ Verification and pin the links to the new head. Then
read the description back on GitHub and check it against the template.
