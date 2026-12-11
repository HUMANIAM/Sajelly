# 🧰 Git tools

The Git commands our [way of working](review_wow.md) uses, and nothing more.
Each tool does one thing. Run them in your terminal or Git Bash. The
[commit guide](git_commit_guide.md) says what to write in a commit.

| Tool | Does one thing |
|---|---|
| [🔄 sync](#-sync) | Start from the latest, and read what others pushed |
| [🔍 inspect](#-inspect) | See your own changes |
| [🧭 compare](#-compare) | See what your branch changes against its base |
| [📝 commit](#-commit) | Record one commit |
| [🩹 fix](#-fix) | Record the fixes for review comments on one commit |
| [🚀 push](#-push) | Publish, only while the PR is open |
| [📥 update](#-update) | Bring main into your branch |
| [🧩 fold](#-fold) | Fold every fix into its original commit, once approved |

## 🔄 sync

Others push too. Read their commits before you build on them.

```bash
git fetch origin               # get the latest from GitHub
git log --oneline HEAD..@{u}   # what others pushed: read these first
git pull --ff-only             # move your branch up to theirs
```

## 🔍 inspect

```bash
git status --short   # which files changed
git diff             # changed, not staged
git diff --cached    # staged: goes into the next commit
```

## 🧭 compare

The base is `origin/main`. For a stacked PR, it is the parent PR's branch.

```bash
git log --oneline origin/main..HEAD   # your commits
git diff origin/main...HEAD           # what they change
```

## 📝 commit

Write the message in a file first.

```bash
git add -- <path>...           # stage the files of this commit
git diff --cached --check      # prints nothing: no conflict markers or stray spaces
git commit -F <message-file>   # record the commit with your message
git show --stat HEAD           # the hash, message and files you recorded
```

## 🩹 fix

`<hash>` is the commit the review comments were made on: the original commit,
or an earlier fix when the comments were on that fix. All fixes for comments
on the same commit go into one fix.

```bash
git add -- <path>...                                    # stage the fixes
git commit --fixup=<hash> -m "$(cat <message-file>)"    # record them as a fix of <hash>
```

Fixes can stack: a fix on a fix still leads back to its original commit.

## 🚀 push

The owner merges in parallel, so push only while the PR is open.

```bash
state=$(gh pr view --json state -q .state)                # OPEN, MERGED or CLOSED
test "$state" = OPEN && git push || echo "⛔ not pushed"   # push only while it is open
```

- 🆕 First push of a new branch: `git push -u origin HEAD`.
- ⛔ Push refused? Someone pushed since you looked: 🔄 sync, then push again.

## 📥 update

While a PR is under review, merge main in and never rebase, so every review
link keeps working. For a stacked PR, merge the parent PR's branch instead.

```bash
git config rerere.enabled true      # once: remember how you fix a conflict
git config rerere.autoUpdate true   # once: reuse that fix when 🧩 fold replays commits
git fetch origin                    # get the latest main
git merge origin/main               # bring it into your branch
```

## 🧩 fold

Only after the reviewer approves. Every fix folds back into its original
commit, and no fix lands on main.

```bash
approved=<hash>                                          # the head the reviewer approved
branch=$(git branch --show-current)                      # your branch
git fetch origin                                         # get the latest main
git rebase --autosquash origin/main                      # fold each fix into its original commit
git log --format=%s origin/main..HEAD | grep '^fixup!'   # prints nothing: no fix left
git diff --quiet "$approved" HEAD && echo "✅ same content"
git push --force-with-lease="$branch:$approved"          # replace the approved head, nothing newer
```

- 🔁 Stopped on a conflict that Git fixed "using previous resolution"? Check
  it, then `git rebase --continue`.
- ❗ A fix left, any other conflict, or no ✅? Don't push. Undo with
  `git rebase --abort` or `git reset --hard "$approved"`, and ask the owner.
