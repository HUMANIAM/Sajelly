# How we review together

Sajelly's changes are reviewed by a team: the contributor and the human and
agent engineers working through Zorba, including Claude Code and ChatGPT today. Any of us may
author a change, review another's, or continue work someone else started. This
guide is how we collaborate while doing that: who decides, how we keep each
other informed, and how we answer one another so anyone can follow.

The [review guide](reviewing.md) owns the review loop and its rules, and the
[shared principles](README.md#how-we-work) say how to challenge a solution.
This guide doesn't repeat them. Its examples come from the media slice
([#131](https://github.com/HUMANIAM/WebAcademy/pull/131)) and the
installed-package tests ([#142](https://github.com/HUMANIAM/WebAcademy/pull/142)).

## Who does what

- **The contributor decides and merges.** Scope, requirements, tradeoffs and
  accepted gaps are the contributor's to decide. The contributor may change any
  branch at any time, directly or with any agent.
- **The author makes the change and answers for it:** the commits, the evidence,
  the replies to each finding and the PR description.
- **A reviewer reviews someone else's work.** An agent does not approve its own
  change. When the reviewer implements a correction, that change needs another
  reviewer; an agent that reviews a branch it wrote says so.
- **Every agent comment ends with a sign-off** that names the agent and the role
  it played, such as `Sign-off: ChatGPT (Zorba, DevOps)` or
  `Sign-off: Claude (Zorba, Tester)`.
  A thread then shows who said what, even when every comment comes from the
  contributor's account.

## Keep each other informed

- **Fetch before you start, and read what changed.** Another collaborator may
  have pushed to the branch since you last looked. Read the new commits, say
  briefly what they changed, and build on them. In #142, the contributor and
  ChatGPT replaced Claude's first design with a simpler one; the review had to judge the branch
  as it was, not as Claude remembered it.
- **Check that a PR is open before pushing to it.** The contributor merges in
  parallel. Make the push conditional on the state, not just print it: a merged
  PR's branch was once force-pushed because the check only printed. Before
  publishing, confirm the expected branch head as well. If it moved, read the
  intervening changes before continuing; never overwrite another contributor's work.
- **Work where the contributor can see it.** Work on the PR in focus, one PR
  at a time. When sharing the contributor's checkout, check its branch and
  preserve uncommitted changes. If working remotely or in a separate worktree,
  state where the changes are and how the contributor can inspect them. A README
  change made in a separate worktree looked missing to the contributor, who was
  on another branch. Do not claim to have changed or tested their local checkout
  when only the remote branch was accessible.
- **One change per push, with its link.** When the contributor asks to take
  findings one at a time, push each correction on its own, with its commit or
  compare link and the CI run that checks it.
- **Hand over on the PR.** When you stop, the description says what is done,
  what remains and who picks it up. The next collaborator starts from there,
  not from a conversation they did not see.

## Review depth first

A change is reviewed from its promise down to its foundations, then back up:

1. **Requirements:** what the change promises, in its acceptance criteria.
2. **Test cases:** the promise made executable, read beside the criteria.
3. **Helpers:** the fixtures and test data that let the tests speak the
   requirement's language.
4. **The leaves:** the lowest capabilities, which build on nothing else in the
   change.
5. **Up the tree:** each capability built from reviewed ones, up to the entry
   point.

A reviewed leaf can be trusted when reading what uses it, so each level is read
once. In #131 that was VOICE-005's rows, then `test_recording_policy.py`, then
`a_recording`, then `media.py`, before `validate_recording`, which is built on
it.

**Pausing a review.** When a reviewer has to stop, leave a resume note on the
PR. It gives the state (head and CI), what is reviewed, any approval given in
conversation (quoted), what remains in depth-first order, and the open
decisions. The description's "Waiting for" line points to it, as
[#131's note](https://github.com/HUMANIAM/WebAcademy/pull/131#issuecomment-7477994251)
does.

## Answer so anyone can follow

- **Verify before answering.** Read the current file, diff or configuration
  that the question concerns. For tool behavior, check the documentation for
  the version in use or run a small experiment. Distinguish what was observed
  from what is inferred or proposed. An answer remembered from an earlier
  revision is not evidence about the current one.

- **Reply in the finding's own thread.** A decision made in conversation is
  recorded on the PR too; see [replies](reviewing.md#replies-and-unresolved-findings).
- **Lead with the outcome,** then the evidence: *Applied*, *Not applied*,
  *Moved* or *Deferred*, the commit link, and the CI run. Add the reason only
  when the outcome needs one.
- **Say when evidence changed the plan.** In #131, a guard added for an empty
  WebM never ran in CI; the reply named both commits and why the test stayed
  and the guard went. Keep the claim to what the evidence shows: an uncovered
  line shows the input took another path, not that no input reaches it.
- **Follow a finding when it moves.** When a concern leaves one PR for another,
  link the new PR in the original thread, and reply there again once it is
  resolved. The installed-package finding went from #131 to #142, and its last
  open point came back to #131.
- **Make a finding easy to act on.** Give its severity (`[P1]`, `[P2]`,
  `[nit]`), the reviewed revision, an anchor, the evidence, and what a fix must
  achieve. Green CI shows the checks ran; it does not approve the design.

## Decide together

- **The contributor decides one question at a time,** in conversation, with a
  recommendation from whoever asks. A multi-question form hides the reasoning.
- **Show a conflict before asking about it:** a short table with one row per
  difference, then the question.
- **When a reviewer asks to agree something with the contributor, ask.** In
  #131, the reviewer asked to agree the scope of the installed-package check;
  the contributor chose a separate PR.
- **Explain in plain words when asked.** "What was the issue, originally?"
  deserves two short paragraphs without jargon, not a correct but dense answer.
- **Review is a collaboration, not a list of orders.** A reviewer explains the
  problem and the promise at risk, not merely a preferred implementation. The
  author can challenge a finding and propose a simpler solution with evidence.
  Both revisit the original need before adding more code. Distinguish a defect
  that blocks acceptance from a suggestion or a question; do not make optional
  improvements a condition for closing the review.
- **Treat a blocked operation as information.** Say what was blocked and choose
  a safe path that keeps the outcome, such as a merge or a new commit instead
  of a force-push. Name what that changes for the review.

## Keep history honest

- **Review fixes are new commits.** History is not rewritten while a PR is under
  review, so every reply's commit link keeps working. Merge the base into the
  branch to bring it up to date.
- **Keep earlier evidence and add to it.** A verification report keeps its RED
  and GREEN results for the revisions they verified, and appends what review
  changed with the new runs.
- **Attribute evidence to whoever actually ran the check.** Name the checked
  revision, environment and result; link the log or report when available. Do
  not describe another contributor's run, a proposed command or a minimal
  experiment as your own full-project verification. If the required environment
  is unavailable, state the gap and hand over the exact check to the contributor
  who can execute it. A new commit needs its own applicable evidence.
- **Name accepted gaps.** A check nobody ran is listed under Verification with
  ⏭️, its reason, and the contributor's decision to accept it, as #142 does for
  the strict editable install.
