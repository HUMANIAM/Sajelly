# Shared business access with individual attribution

**Status:** Deferred proposal; review with access architecture.

**Context:** Trusted helpers share business information, but changes must remain individually attributable.

## Decision proposed

Resolve individual access keys to stable actor identities within one shared business scope. Keep non-reversible key verifiers and revocation state separate from actor history. Authorize protected operations and recheck authorization before delayed results or writes.

Record authenticated actors on changes. Never trust a posted actor identity or expose raw keys in history, provider prompts, media URLs or logs. Protect key provisioning and revocation.

## Rationale and consequences

Owner-based filtering prevents shared work; one shared key loses individual attribution and revocation. A recording reference is not authorization.

[Access requirements](../../../requirements/access.md)
