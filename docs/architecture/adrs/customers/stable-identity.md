# Stable customer identity and transactional uniqueness

**Status:** Deferred proposal; review with financial storage.

**Context:** Names may change or be shared by different customers. Concurrent creation can produce duplicates.

## Decision proposed

Use stable customer identities for sale associations. Define the identifying combination in the domain rules and enforce it transactionally in storage, with consistent representation of absent optional fields. Preserve supplied text and do not infer normalization rules.

An unresolved match or uniqueness conflict blocks confirmation without partial writes or reassociation. A corrected name keeps the same customer identity. Customer matching alone does not identify a sale to replace.

## Rationale and consequences

Names as foreign keys break corrections. Application-only uniqueness checks admit races. Stable identities and transactional constraints require explicit conflict resolution.

[Customer requirements](../../../requirements/customers.md) · [Draft requirements](../../../requirements/drafts.md)
