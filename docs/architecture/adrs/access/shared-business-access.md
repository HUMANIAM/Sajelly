# Shared business access with individual attribution

**Status:** Proposed for engineer review.

**Requirements:** [ACCESS-001–ACCESS-003](../../../requirements/access.md), [DRAFT-006](../../../requirements/drafts.md#draft-006--resume-unfinished-work), and [DRAFT-007](../../../requirements/drafts.md#draft-007--preserve-record-history).

## Context

The owner and trusted helpers work on the same business information, including each other's unfinished drafts and source audio. Access keys identify individuals, but the creator of an entry does not own an exclusive permission boundary. Attribution must survive key revocation without exposing the secret.

## Decision

Use one shared business scope for the MVP. The API/access boundary resolves each valid individual key to a stable actor identifier. Store a non-reversible key verifier and revocation state separately from that identifier; do not retain or return raw keys in business history.

Authorize every protected operation, including customer search, processing results, recording playback, review, correction, confirmation, and history. Recheck current authorization before a delayed result is published or a mutation commits, so an earlier request's access decision does not authorize later work indefinitely.

Record the authenticated actor on attributable changes and confirmation receipts. A posted actor or owner identifier cannot replace this identity. Revocation blocks access while retaining earlier attribution and all business history for remaining authorized users.

Provider credentials stay in the backend. Individual access keys do not enter provider prompts, media URLs, or operational logs. Key provisioning and revocation are secured operational actions, not a new account or role system.

## Alternatives and consequences

Owner-based filtering conflicts with shared access and prevents helpers from continuing work. A single shared key loses individual attribution and revocation. Individual keys with a shared data scope satisfy both needs, while making confidentiality depend on protecting and revoking each trusted person's secret.

A review bundle or recording reference is not a standalone permission token. The access boundary must still protect it when another session requests it.

## Review focus

Exercise a helper's access to another person's draft and audio, a revoked key during delayed processing, and history retrieval after revocation. Reject unauthorized operations without exposing stored details or changing records.

[Architecture](../../README.md#4-components-and-responsibilities)
