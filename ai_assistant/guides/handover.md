# Engineering Handover

**A handover communicates engineering meaning, not engineering history.**

A role handover is a short entry point to its contribution, for the next engineer and for a human returning to the activity years later. It is not a second PR description, a technical specification or a delivery report. Follow the [Documentation Guide](documentation.md) and [Writing Guide](writing_guide.md).

## Content

Write a short, role-specific summary. Use these headings when helpful:

- **Contribution:** What the role contributed and why it matters, in clear language.
- **Engineering artifacts:** Links to the authoritative knowledge affected by the contribution. Use precise sections or IDs when useful.
- **Handover:** What the receiving engineer needs to understand, including any material constraint, unresolved decision or exclusion not evident from the linked artifacts.
- **PR:** Link the contribution PR when published (or reference the activity's existing PR link). The PR provides the changeset and review history.

Keep only information that helps the reader understand the contribution and continue the work. Follow the [Documentation Guide's ownership principle](documentation.md#describe-what-the-artifact-owns): communicate the contribution without prescribing the receiving role's work. Reference the approved intent and earlier role handovers where needed; do not restate them. Create a handover when it serves a communication need, not to complete a checklist.

## Ownership

| Source | Owns |
| --- | --- |
| Intent | The contributor's need and approved scope |
| Role handover | A first glance at the role's contribution and the context the next engineer needs |
| Authoritative engineering artifacts | Product, requirements, architecture, design, code, tests and other engineering knowledge |
| PR description | Changeset, review route, verification summary and review status |
| Git, PR discussion and verification evidence | Detailed changes, decisions during review, revision history and executed checks |

Do not copy PR descriptions, review findings, approvals, status, commit history, CI results or detailed verification evidence into role handovers. Link their owners. Keep lasting engineering decisions and rationale in the appropriate authoritative artifacts. Dedicated verification reports retain their own purpose and contract; they are not role handovers.

## Example — System Analysis

**Contribution**

Extended VOICE-005 to define the recording duration constraint and its acceptance conditions. Aligned the existing validation scenarios to keep the requirements consistent.

**Engineering artifacts**

VOICE-005 — Record Customer Information (link to its authoritative definition).

**Handover to Architect**

Design a solution that enforces the recording constraints while preventing unbounded resource consumption during decoding.

**PR**

Link to the contribution PR.

## Review

Can a reader understand the contribution at a glance and find the engineering details through its references? Would the handover remain useful after the PR is merged? Remove repeated or transient information. Check that the next engineer has the necessary context without guessing.
