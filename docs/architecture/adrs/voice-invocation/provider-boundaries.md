# Provider invocation outside business authority

**Status:** Proposed for engineer review; refined on 2026-12-11.

**Context:** A provider may misunderstand information or fail. Its output cannot be authoritative business data.

## Decision

The [Speech Model](../../speech_model.md) hides provider protocols and operates on supplied context. The caller owns interaction state and applies proposed changes. Separate malformed responses from successful clarification and financially invalid stated values.

No provider has storage, access-key or confirmation authority. Provider calls occur outside confirmed-write transactions.

## Rationale and consequences

A replaceable, stateless component keeps financial rules and interaction ownership in Sajelly. Provider substitution and scripted testing do not prove interpretation accuracy. Later durable submission handling retains the original submission identity on retry, rejects changed intent or audio under that identity, and prevents stale results from applying to newer revisions. Review feedback belongs to the reviewed revision. Recovery details remain for storage work.

[Speech Model requirements](../../../requirements/speech_model.md) · [Interaction Service](../../interaction_service.md)
