# Reviewing Sajelly changes

This guide defines the shared review process for the contributor and agents
to Sajelly. Contributors may author changes or review another contributor's
work. At least one contributor other than the author reviews the change;
an author's explanation is not independent approval. How the contributor and
agents collaborate during a review is in [How we review together](review_wow.md).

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

**Publish → feedback → discussion → corrections → replies and resolution → rereview.**

1. **Prepare a focused change.** The author follows the agreed
   [work-package and slice boundaries](README.md#one-phase-per-review), inspects
   the diff against its actual base, and runs checks appropriate to the change.
   Use the [Git guide](git_tool_guide.md#inspect-a-branch-against-its-base),
   [commit guide](git_commit_guide.md), and
   [PR description guide](pr_description_guide.md) for their respective steps.
2. **Publish the finished slice when authorized.** Push it and open or update
   its PR so review can start. For work spanning several PRs, publish each
   finished slice as a draft PR before continuing with the next authorized
   slice. Branch in dependency order; target an unmerged parent's branch and
   state the dependency so each diff remains focused.
3. **Review the current revision.** The reviewer reads the relevant context and
   diff, checks CI findings and verification evidence, and challenges the result
   against its requirements. Identify the reviewed revision and give each
   finding a file or line, the problem, its effect, and a suggested correction
   or question. CI findings supplement the review; passing CI is not approval.
4. **Work through feedback together.** Confirm each finding against the code,
   the requirements and the CI evidence before acting on it. A confident
   finding can be wrong; a passing test run, for example, can refute it.
   Apply clear corrections and discuss
   ambiguous findings, alternatives, and disagreements with the reviewer.
   Involve the responsible owner when requirements or architecture change.
   Record agreed decisions in their authoritative project documents so later
   contributors do not inherit conflicting rules.
5. **Publish the agreed corrections when authorized.** Keep review fixes
   focused, self-review the diff, and run the relevant checks. When publication
   is being held until questions are settled, keep the changes local. Respect
   requests to address findings one at a time or to batch the fixes.
6. **Reply and resolve addressed findings.** Reply to every substantive finding
   using the rules below. The published revision must contain the correction
   before a thread is closed as applied.
7. **Rereview.** The reviewer examines the corrections and remaining findings
   against the updated revision. Repeat the loop until the current review is
   complete. Keep the PR description's verification and review status current.

## Challenge the solution, not just the code

Treat a review finding as a hypothesis about a broken or unverified promise,
not an instruction to add code. State the problem, observable consequence and
expected evidence before prescribing a correction. The reviewer and author
should:

1. Check the requirement and its owner. Ask whether a constraint has product
   value; do not silently relax it to avoid implementation effort.
2. Check the existing implementation and its dependencies. Use the smallest
   experiment or regression test that can confirm or refute the finding.
3. Choose the simplest correction that keeps the agreed promise. Prefer removing
   unnecessary restrictions or duplicated mechanisms over repairing an
   increasingly elaborate workaround, when the responsible owner agrees.
4. Keep evidence, decisions and scope distinct. If a concern is project-wide
   rather than part of the capability, move it to a focused PR, link the
   dependency, and verify the combined revision before delivery.
5. Update the owning requirements, design, tests and verification report when a
   contract changes. Preserve historical evidence against its original revision;
   record new results separately.

The reviewer owns the quality of the proposed feedback, including its scope and
assumptions. Retract or refine a finding when evidence contradicts it. A reviewer
who implements the correction becomes an author of that change; another
contributor must review it. Do not equate resolving a thread with independent
approval or permission to merge.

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

## Reviewable changesets

- Deliver small, focused PRs with a clear contribution to the activity's
  outcome. Follow the agreed changeset intentions and
  [review scope](README.md#one-phase-per-review).
- Inspect the actual state that authorizes behavior, including differences
  between persisted state, rendered or transported snapshots, and mutation
  inputs. Consider missing, empty, stale, partial, and conflicting inputs,
  failure paths, and any success claim without a real state change.
- Every production change has at least one relevant test demonstrating its
  behavior. Documentation and tooling changes use checks appropriate to their
  outcome. For changed runtime behavior, lint, type checks, or a build alone
  do not demonstrate that the user flow works.
- Review applicable [CI gates](quality_gates.md) for the latest published
  revision. Fix failures within the agreed scope and report verification gaps
  honestly. Failed, missing, cancelled, skipped, or pending checks are not
  passing evidence. Applicable CI must pass before reporting delivery complete;
  say when no workflow covers a change instead of claiming CI passed.
- Follow the [commit guide](git_commit_guide.md) and the exact
  [PR description contract](pr_description_guide.md#description-contract).
  Show dependencies, review order, and each direct parent, distinguishing
  planned slices from published PRs.
- Give each changed file a concise
  [GitHub file comment](pr_description_guide.md#file-comments) explaining its
  contribution to the review.
- Review code, interfaces and their documentation against
  [documenting code as a contract](documentation.md#document-code-as-a-contract).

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
