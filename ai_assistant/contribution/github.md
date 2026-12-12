# <img src="https://github.githubassets.com/favicons/favicon.svg" width="28" alt=""> GitHub

Our tools for publishing contributions, communicating with reviewers and integrating reviewed work. Run commands from your Git repository with the [GitHub CLI](https://cli.github.com/). You can do the same operations on the website. Use actual values for variables such as the PR number, file, head and reviewer.

## 🔑 Connect

```bash
gh auth login                    # connect my account
gh auth status                   # check which account I am using
```

## 📤 Publish

After publishing the branch with [Git](git.md#-publish), prepare `pr.md` from the [template](pull_request_template.md).

```bash
gh pr create --draft --base main --title "$title" --body-file pr.md
```

For a stacked PR, set the base to the parent branch.

## 🏷️ Organize

```bash
gh pr edit --add-assignee "@me"       # identify the owner
gh pr edit --add-label documentation # label the kind of change
gh pr edit --milestone "$epic"        # connect to the epic, if applicable
```

## 🔍 Inspect

```bash
gh pr view                       # read the contribution
gh pr view --comments            # read the conversation
gh pr diff                       # inspect the changes
gh pr checks                     # inspect verification results
gh pr view --web                 # open the PR in the browser
```

## 📎 Annotate

```bash
pr=$(gh pr view --json number -q .number)
head=$(gh pr view --json headRefOid -q .headRefOid)
gh api "repos/{owner}/{repo}/pulls/$pr/comments" \
  -f body="$note" -f path="$file" -f commit_id="$head" -f subject_type=file
```

Use a repository-relative file path and a short explanatory note.

## 🙋 Invite review

```bash
gh pr ready                      # mark the contribution ready
gh pr edit --add-reviewer "$reviewer"
```

## 💬 Communicate

```bash
gh pr comment --body-file comment.md # post a message or start the tracker
gh pr edit --body-file pr.md         # refresh the description
```

Update an existing tracker comment using its numeric comment ID:

```bash
gh api -X PATCH "repos/{owner}/{repo}/issues/comments/$comment_id" \
  -f body="$(cat tracker.md)"
```

Reply to a review comment using its original numeric comment ID:

```bash
gh api "repos/{owner}/{repo}/pulls/$pr/comments/$comment_id/replies" \
  -f body="$(cat reply.md)"
```

Use the browser to inspect and resolve specific review threads after the correction is published. Do not mark unrelated threads resolved.

## 🔎 Review

```bash
gh pr review --comment --body-file review.md
gh pr review --request-changes --body-file review.md
gh pr review --approve --body-file review.md
```

Choose one action according to the review outcome. Approval requires independent assessment.

## 🔄 Check the current state

```bash
gh pr view --json state,headRefOid,reviewDecision
gh pr checks
```

Confirm the open state, current head, review decision and evidence before acting.

## 🔀 Integrate

After approval, required checks and folding fixes, confirm the verified final head and use its SHA for the merge:

```bash
gh pr merge --merge --match-head-commit "$head"
```

Only the owner authorizes publication and integration. See the [CLI reference](https://cli.github.com/manual/gh_pr) and [review comment API](https://docs.github.com/en/rest/pulls/comments) for command details.
