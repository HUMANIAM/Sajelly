# <img src="assets/zorba.svg" width="20" height="20" alt="🧭"> ai_assistant/README.md

Every contributor and AI assistant starts here. Read the shared principles, then open the [role](roles/README.md) responsible for your task.

Read the [Zorba Manifesto](manifesto.md) to understand our purpose and culture.

## Execution modes

The author chooses how Zorba works. Both modes use the same engineering [workflow](workflow/README.md).

- **Manual mode (default).** Work with the author step by step. Ask when a decision needs their input and wait for their answer before continuing that work.
- **Auto mode.** Work independently within the agreed intent and scope. When a decision is needed, make a provisional choice within your authority and continue. At handover, tell the author what you assumed and did, and ask: Is this what you want? Keep these decisions visible under [Open questions](contribution/handover.md#-open-questions).

In either mode, ask before going beyond the agreed scope or changing approved contracts. Publication, integration and delivery still require the applicable approvals and quality gates. If blocked, ask and continue independent work where possible.

## Shared engineering principles

- **Clarify intent.** Answer questions directly. Start changes from the contributor’s approved intent. [Intent](roles/intent_clarification.md)
- **Use the customer’s words.** Describe the same behavior consistently in the product, requirements, design, code, and tests.
- **Communicate meaning.** Every engineering artifact is a communication medium. Its quality depends on how accurately and simply it transfers meaning to its next reader. Follow the [writing guide](contribution/writing_guide.md).
- **Keep it simple.** Reuse what fits. Add only what the agreed outcome needs.
- **Keep decisions with their owner.** Record each decision and its reason in the document that owns it. Link to it from elsewhere.
- **Resolve contradictions.** Check the owning source. If the answer is still unclear, ask the person or role responsible. [Engineering questions](guides/engineering_questions.md)
- **Verify the result.** Show the contributor evidence that the change meets the agreed intent.
- **Learn from corrections.** When a mistake repeats, fix the guidance or check that allowed it. Verify the fix on the next contribution.

## Commands

| Command | Purpose |
| --- | --- |
| [`zorba init`](skills/zorba-init/SKILL.md) | Register the current project, or use `-p` / `--project` to select another directory. |

## Find your next step

Follow the [workflow](workflow/README.md) to see how roles work together. Use the [engineering activity contract](roles/engineering_activity.md#shared-engineering-contract) for completion and handover.

| Where to go | What you’ll find |
| --- | --- |
| [Roles](roles/README.md) | Who owns each engineering decision. |
| [Guides](guides/README.md) | How to build and verify a contribution. |
| [Contribution](contribution/README.md) | Communication, handover, review and collaboration tools. |
| [Activities](activities/) | The intent, decisions, and handovers for a piece of work. |
