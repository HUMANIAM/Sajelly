# Carry review and verification lessons into Zorba

**Author:** Contributor (captured by Zorba / ChatGPT)  
**Category:** `doc`  
**Date:** 2026-12-04

## Intent

The contributor wants the lessons and way of working discovered during the media
and quality-infrastructure work packages to become durable engineering knowledge
that all Zorba contributors can use, rather than remain in a conversation.

## Scope

**In:** Reusable engineering guidance derived from [PR #131](https://github.com/HUMANIAM/Sajelly/commit/580fc28992cc908bb8ac6ba444f95a36bdc0bcb5) and [PR #142](https://github.com/HUMANIAM/Sajelly/commit/14eb850d06b1015e6e64018819ca16a80c9f99c2), in a separate documentation PR. The contributor also requested a DevOps role and guide, carrying the merged #142's development/test environment lessons forward; deployment work is deferred. The contributor also asked for a team review way of working, [How we review together](https://github.com/HUMANIAM/Sajelly/blob/89f51e89e5d61f18731cf546e97aca37ba52953e/ai_assistant/guides/review_wow.md), with Claude's lessons from the same reviews.

**Out:** Changes to the implementation PRs, runtime behavior, requirements,
packaging configuration or CI execution.

## Completion conditions

- Future contributors can find the lessons in their owning roles and guides.
- The guidance explains how to return to the problem, challenge complexity,
  reuse existing capabilities, verify before changing code, and separate
  build-artifact verification from behavioral verification.
- Zorba can route infrastructure activities to the DevOps Engineer, and future contributors can reproduce the agreed way of working using the DevOps guide.
- The separate PR is available for contributor and independent review.

## Clarification questions

None — the requested documentation contribution is clear.

## Review

**Status:** Awaiting contributor review of captured wording.  
**Contributor decision:** Separate knowledge PR explicitly requested in conversation;
final acceptance of the proposed wording and merge remain pending.
