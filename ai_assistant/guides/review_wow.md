# How we review together

Changes are reviewed by a team: the contributor and the human and
agent engineers working through Zorba, including Claude Code and ChatGPT today. Any of us may
author a change, review another's, or continue work someone else started. This
guide is how we collaborate while doing that: who decides, how we keep each
other informed, and how we answer one another so anyone can follow.

The [Zorba Reviewer](../roles/reviewer.md) owns the assessment procedure and finding format used for self-review and independent review. This guide owns collaboration, publication, discussion and resolution. Both engineers apply the same engineering guides and agreed task contract.

## Review as an engineering activity

A review is an engineering activity in its own right, whether the author examines
their own changes or an independent reviewer examines another contributor's work.
When a contributor initiates a review activity, Zorba captures their intent under
the [intent guide](intent.md), including the contribution being reviewed and why.
The contributor can participate as both the client of Zorba and an engineer.
Record findings, their evidence and agreed disposition on the PR; preserve lasting
engineering lessons in their owning artifacts. No code change is required merely
to complete a review. Self-review remains distinct from independent approval.

## The review loop

**Publish → feedback → discussion → corrections → replies and resolution → rereview → fold and merge.**

1. **Prepare a focused change.** The author follows the agreed
   [work-package and slice boundaries](README.md#one-phase-per-review), inspects
   the diff against its actual base, and runs checks appropriate to the change. Apply the [same assessment standard](../roles/reviewer.md#3-assessment) in self-review that the independent reviewer uses.
   Use the [Git guide](git_tool_guide.md#inspect-a-branch-against-its-base),
   [commit guide](git_commit_guide.md), and
   [PR description guide](pr_description_guide.md) for their respective steps.
2. **Publish the finished slice when authorized.** Push it and open or update
   its PR so review can start. For work spanning several PRs, publish each
   finished slice as a draft PR before continuing with the next authorized
   slice. Branch in dependency order; target an unmerged parent's branch and
   state the dependency so each diff remains focused.
3. **Review the current revision.** Apply the [review assessment and communication contract](../roles/reviewer.md#3-assessment) independently to the current revision. CI findings supplement the review; passing CI is not approval.
4. **Work through feedback together.** Confirm each finding against the code,
   the requirements and the CI evidence before acting on it. A confident
   finding can be wrong; a passing test run, for example, can refute it.
   Apply clear corrections and discuss
   ambiguous findings, alternatives, and disagreements with the reviewer.
   Involve the responsible owner when requirements or architecture change.
   Record agreed decisions in their authoritative project documents so later
   contributors do not inherit conflicting rules.
5. **Publish the agreed corrections when authorized.** Keep review fixes
   focused, as [review commits](#review-commits). Self-review the diff, and run
   the relevant checks. When publication
   is being held until questions are settled, keep the changes local. Respect
   requests to address findings one at a time or to batch the fixes.
6. **Reply and resolve addressed findings.** Reply to every substantive finding
   using the rules below. The published revision must contain the correction
   before a thread is closed as applied.
7. **Rereview.** The reviewer examines the corrections and remaining findings
   against the updated revision. Repeat the loop until the current review is
   complete. Keep the PR description's verification and review status current.
8. **Fold and merge.** Once the contributor approves,
   [fold the review commits into the commits they address](#fold-and-merge-after-approval),
   then merge with a merge commit.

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

- **Tag every PR.** GitHub is how the owner and reviewers talk. Every PR shows:
  - 🎯 **Milestone:** the ID of the epic we're working in, such as `EPIC-002`,
    also for improvements found along the way.
  - 🏷️ **Labels:** one per kind of change, such as `documentation`, `feature`
    or `review`.
  - 👤 **Assignee:** the contributor who owns the work.
- **Fetch before you start, and read what changed.** Another collaborator may
  have pushed to the branch since you last looked. Read the new commits, say
  briefly what they changed, and build on them. A collaborator may even have
  replaced the design you remember with a simpler one: review the branch as it
  is, not as you remember it.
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

## Review progress

The [assessment procedure](../roles/reviewer.md#review-depth-first) defines the applicable depth-first review order.

**Pausing a review.** When a reviewer has to stop, leave a resume note on the
PR. It gives the state (head and CI), what is reviewed, any approval given in
conversation (quoted), what remains in depth-first order, and the open
decisions. The description's "Waiting for" line points to it.

## Answer so anyone can follow

- **Keep it short and simple.** Reviews, replies and status notes follow the
  [Writing Guide](writing_guide.md): plain words, short lines and meaningful
  icons. If the contributor cannot read it at a glance, shorten it.
- **Verify before answering.** Read the current file, diff or configuration
  that the question concerns. For tool behavior, check the documentation for
  the version in use or run a small experiment. Distinguish what was observed
  from what is inferred or proposed. An answer remembered from an earlier
  revision is not evidence about the current one.

- **Reply in the finding's own thread.** A decision made in conversation is
  recorded on the PR too; see [replies](#replies-and-unresolved-findings).
- **Lead with the outcome,** then the evidence: *Applied*, *Not applied*,
  *Moved* or *Deferred*, the commit link, and the CI run. Add the reason only
  when the outcome needs one.
- **Say when evidence changed the plan.** When a guard added for an edge case
  never runs in CI, the reply names both commits and why the test stays and the
  guard goes. Keep the claim to what the evidence shows: an uncovered line shows
  the input took another path, not that no input reaches it.
- **Follow a finding when it moves.** When a concern leaves one PR for another,
  link the new PR in the original thread, and reply there again once it is
  resolved.
- **Make a finding easy to act on.** Use the [review communication contract](../roles/reviewer.md#4-communicate-the-review). Green CI shows the checks ran; it does not approve the design.

## Decide together

- **The contributor decides one question at a time,** in conversation, with a
  recommendation from whoever asks. A multi-question form hides the reasoning.
- **Show a conflict before asking about it:** a short table with one row per
  difference, then the question.
- **When a reviewer asks to agree something with the contributor, ask.** Moving
  a concern to its own PR, for example, is the contributor's call.
- **Explain in plain words.** "What was the issue, originally?"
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

- **Review fixes are review commits, folded in before merge.** While a PR is
  under review, each fix is its own [review commit](#review-commits), so every
  reply's commit link keeps working. Merge the base into the branch to bring it
  up to date. Once the contributor approves,
  [fold the review commits and merge](#fold-and-merge-after-approval). Main keeps
  the designed commits, with hashes that never change.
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
  ⏭️, its reason, and the contributor's decision to accept it.

## Review commits

During a review, each fix is its own `review` commit, so every reply can link
to a commit that does not change.

```text
review(<component>): <what changed, as an action>

<Optional short note on the finding>

Addresses: <short hash> <subject of the commit it fixes>
Finding: <link to the review comment>
Task: <task-id-task-name>
```

- **Addresses** names the original commit on the PR that the fix belongs to.
- **Finding** links the review comment. When the finding came up in
  conversation, record it on the PR first and link that comment.

### Fold and merge after approval

Once the contributor approves:

1. Check that the branch head is the approved head and already contains the
   latest base.
2. Fold each review commit into the commit it addresses: rebase onto the base,
   move each review commit right after the commit its `Addresses` line names,
   and mark it `fixup`. The original commit keeps its message. An agent
   prepares this from the `Addresses` lines.
3. Check that nothing changed: `git diff <approved head> HEAD` prints nothing.
4. Push with `git push --force-with-lease=<branch>:<approved head>`.
5. Merge with a merge commit. The commits keep their hashes on main.

## Replies and unresolved findings

Keep replies short and specific. For an applied correction, “Applied” or
“Changed” with a link to the fixing commit or updated file is enough. Add a
short explanation only when it helps the reviewer understand the resolution.

Resolve a finding once the agreed correction is present in the published review
revision and the relevant check supports it. A reply alone does not establish
that the correction was made. Do not resolve a thread merely to clear the list.

If a finding remains unresolved, reply with the current question, the missing
information, a proposed alternative, or the reason for disagreement, and leave
the thread open. A justified decision not to change something is a valid
resolution once agreed with the reviewer; do not silently ignore a finding.

A review can also happen in conversation. Record its findings and decisions on
the PR: log them as a review cycle in the description, and quote an approval
given in conversation in a PR comment. Then link that comment from the artifact
that records the approval.

When later discussion changes an earlier decision, update the affected
documents and leave a brief clarification on the original thread. Distinguish
an applied change from a suggestion or a decision still awaiting agreement.

## Publication and phase boundaries

Follow the current publication instructions. A request for review or local
discussion does not itself authorize pushing, publishing comments, changing
PR metadata, or merging. Existing authorization remains valid within its scope;
respect any later instruction to hold publication while feedback is discussed.

Completing a review, resolving threads, or passing CI does not automatically
authorize merging or starting the next work package. Keep the agreed contributor
approval and phase boundaries. Report who reviewed, what was addressed, and
what remains open without presenting self-review as independent sign-off.

The reviewer should be able to start with the PR description and diff, then
follow the relevant source, decisions, and evidence. Separate phase or
verification reports are not mandatory reviewer reading.
