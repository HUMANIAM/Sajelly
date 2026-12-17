# FEAT-002 — Individual entry review

Parent: [EPIC-001](../../README.md). Status: planned, not implemented.

## Description

Give the import reviewer a separate workspace for comparing each proposed entry
with its original photo, correcting it, and accepting or rejecting it.
Administrators can also compare proposals and the full source page to inspect
whether an entry was missed. Keep this work out of the main voice screen.

## Requirements and dependencies

Requirements: `IMG-003`, `IMG-005`, `IMG-006`, `SYS-003`.
Dependencies: `FEAT-001`; confirmation and candidate-format decisions in
`TASK-002`; design approval. Architecture: Photo Import Handler and client;
no direct client or model write to Ledger Store.

## Acceptance criteria

1. Given several proposals, the reviewer can compare the source, correct one
   entry, and accept or reject entries separately; changing one does not approve another.
2. Given missing or ambiguous information, the workspace exposes it and prevents
   confirmation until the agreed validity and customer-resolution rules are met.
3. Given correction after an acceptance/confirmation snapshot, the old snapshot
   cannot authorize saving changed details; another review is required.
4. Given a page with a known omitted entry or zero proposals, the administrator
   can inspect the original photo and all proposals to identify the omission.
5. Given another role, a stale page, network failure, or an interrupted session,
   unauthorized changes are denied and displayed decisions reconcile with stored
   decisions before further mutation; review alone does not claim ledger success.

## Definition of Done

`TASK-006` is reviewed and merged. Requirement-labelled UI/service integration
tests cover individual correction, rejection, uncertainty, source access, roles,
and stale decisions. Android/browser evidence shows source comparison and
omission inspection. The approved review/confirmation distinction is visible
in design and tests. Actual financial saving remains the Ledger Service's job.
