# Stable customer identity and transactional uniqueness

**Status:** Proposed for engineer review.

**Requirements:** [CUST-001–CUST-003](../../../requirements/customers.md), [SALE-001](../../../requirements/sales.md#sale-001--sale-information), [DRAFT-001](../../../requirements/drafts.md#draft-001--confirm-replacement-of-saved-records), and [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft).

## Context

Names and identifying notes help distinguish people but can be corrected. Distinct people may share names, and two helpers may create or rename customers concurrently. A name match cannot safely identify a sale to replace.

## Decision

Reference customers by stable internal identity and associate sales through that identity. Search returns candidates with their distinguishing information; an unresolved match remains a blocking issue. Matching another customer's identifying combination does not silently merge people or move financial associations.

Customer and Sale Rules define one identifying combination used consistently by validation and the database. Absent optional fields have one canonical representation for uniqueness enforcement. Preserve the original supplied text for review and evidence; do not invent name splitting, honorific removal, or phonetic equivalence.

The database enforces uniqueness at commit as well as during draft validation. A concurrent creation or rename that violates it fails the whole confirmation transaction and returns the existing match for clarification. Correcting the intended person's identity fields preserves their identifier and existing associations.

A draft also identifies its intended operation and any saved record selected for replacement. Resolving a customer is not permission to replace an arbitrary sale. If the action or target remains unclear, request clarification before confirmation.

## Alternatives and consequences

Using names as foreign keys breaks corrections and conflates different people. Checking uniqueness only before saving admits concurrent duplicates. Stable identities plus transactional constraints avoid those failures, but require consistent optional-field treatment and explicit conflict handling.

Detailed normalization must preserve the requirements' identifying semantics and receive approved examples where ambiguous. The interpreter cannot establish those rules itself.

## Review focus

Consider identical names with different notes, omitted optional fields, a rename collision, and concurrent identical customer creation. In every conflict, verify that no partial sale or reassociation remains.

[Architecture](../../README.md#5-state-and-interaction-contracts)
