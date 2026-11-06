# FEAT-001 — Photo submission and candidate extraction

Parent: [EPIC-001](../../README.md), legacy `EP-05`. Status: planned, not implemented.

## Description

Let an authorized contributor take or choose a notebook photo and deliver it,
with candidate customer/financial information, to an authorized reviewer.
Keep extraction inside the existing backend through its external Image Adapter;
retain the supplied [workflow example](notebook-image-import-workflow.png) as a
reference, not a replacement for the approved architecture.

## Requirements and dependencies

Requirements: `IMG-001`, `IMG-002`, `IMG-005`, `UX-006`, `SYS-003`.
Dependencies: approved planning and design; `DEP-001` runtime/access and
`DEP-002` sample-informed import contract. See [tasks](../../tasks.md).
Architecture: API, Photo Import Handler, Image Adapter; `AD-04`, `AD-09`.

## Acceptance criteria

1. Given the Android main screen, the small camera action supports taking or
   choosing a photo without introducing a dashboard; cancellation saves nothing.
2. Given an authorized upload, the original image and review assignment become
   accessible to the permitted reviewer. Unauthorized access is denied.
3. Given successful extraction, each result is an unreviewed candidate associated
   with its image; the ledger remains unchanged.
4. Given unclear handwriting, missing fields, zero results, or provider failure,
   uncertainty or failure is visible. No fabricated name, amount, or customer
   identity is used; review of the original remains possible.
5. Given retry or partial failure, no orphaned image is exposed, no duplicate
   financial entry is created, and delivery/extraction states are honest.

## Definition of Done

`TASK-004` and `TASK-005` are reviewed and merged; their requirement-labelled
integration evidence passes; the camera main path and common failures are
exercised on Android/browser. Image access and persistence are verified against
real approved services. Class/source links and task/commit/PR records are updated.
No extraction result is reported as a confirmed ledger entry.
