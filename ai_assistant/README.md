# 🤖 AI assistant

Start with the [workflow](workflow/README.md) to see how an intent becomes working software and how the contributor reviews the result.

| Where to go | What you’ll find |
| --- | --- |
| [Roles](roles/) | Who owns each engineering decision. |
| [Guides](guides/README.md) | How to write, build, and verify a contribution. |
| [Contribution](contribution/README.md) | The review loop and the Git and GitHub tools. |
| [Activities](activities/) | The intent, decisions, and handovers for a piece of work. |

## Shared engineering principles

Every engineering role follows the [Engineering Activity contract](roles/engineering_activity.md#shared-engineering-contract) and starts from the owner's [intent](roles/intent_clarification.md).

- **Intent first.** Every piece of work starts from the owner's intent: a few lines in their own words, written down by Zorba and approved by the owner. Specialists realize it within their own responsibilities. Ordinary questions and exploration need no intent.
- **Maintain project knowledge.** Update affected authoritative artifacts in their owning locations; never leave accepted system knowledge solely in an activity handoff.
- **One system, different perspectives, one customer reality.** Start with the customer's actual experience. Understand their environment, needs, difficulties and way of working; work closely with them and see the product from their perspective. The product definition connects that reality to the requirements, architecture, design, code, tests and the system's operation in the field. These artifacts describe the same system from different perspectives, in the domain's words, so a change in the product finds its place in each without translation. The product remains a reference throughout the engineering lifecycle, not just at its beginning. Contributors and agents wear different hats on that system: product, analyst, designer, developer, tester, DevOps. Whatever the hat, each contributes to the whole system, not to a part in isolation.
- **Engineering artifacts are communication interfaces.** Design engineering artifacts as communication interfaces between humans and AI. Make them clear, navigable, faithful, and pleasant to read. See the [Writing Guide](guides/writing_guide.md).
- **Preserve meaningful communication.** The `ai_assistant/` workspace connects AI engineers, reviewers and future maintainers. A maintainer must be able to understand the software and the human reasoning that shaped it without access to earlier AI conversations.
- **Improve how we work.** Every agent proactively learns from its own work, review findings and contributor corrections. Repeated corrections are evidence of workflow failure: investigate why the established knowledge was not applied, not just what needs fixing in the contribution. Improve, simplify or remove the relevant role, guide, workflow or check at its source; verify that the improvement addresses the cause. Carry lasting lessons into the shared workspace through reviewed changes, not private memory. Do not wait for the contributor to request each improvement. Improve related knowledge within the current contribution; record independent improvements for separate focused PRs. Respect agreed scope and review gates. See [Keep agent knowledge in the workspace](guides/documentation.md#keep-agent-knowledge-in-the-workspace).
- **Review the contribution, not the paperwork.** Every activity produces a meaningful project or engineering-workspace artifact, or a recorded decision not to proceed. Link authoritative sources rather than duplicate them. Invoke only the roles needed.

These rules apply to all roles, including direct specialist work and autonomous work. The linked contract defines completion and handover obligations. Where older Sajelly guidance conflicts with these principles, the shared contract takes precedence. Sajelly remains self-contained inside WebAcademy; detailed protocols belong to their owning roles, workflows and guides, not this entry point.
