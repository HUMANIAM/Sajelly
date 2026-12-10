# Docker development for Sajelly

**Author** Ibrahim

**Category** `chore`

**Date** 2026-12-10

## Intent

Ibrahim wants to edit Sajelly in VS Code and use Codex on his host while running
backend builds, compilation, startup, debugging and tests in Docker. His host
has limited disk space, and he needs to be able to access files the container
generates.

## Scope

**In**

- Reuse the existing Docker setup where possible and mount the checkout for live edits.
- Install only the dependencies needed for development and tests inside Docker.
- Document and verify the everyday workflow for the Sajelly backend.

**Out**

- Host installations of Python, virtual environments, compilers or project dependencies.
- Changes to application architecture or business logic.
- Extra services or frameworks unless required.
- Deletion of existing files, images or volumes without Ibrahim's approval.

## Completion conditions

- Ibrahim can build, compile, start, debug and run tests inside Docker.
- Source edits are immediately available in the container, and generated files
  are accessible from Ibrahim's host account.
- The image and build avoid unnecessary dependencies and cache usage.
- The documented commands demonstrate wheel creation, startup and the test
  result on the checkout. The requested passing test run remains a completion
  condition.

## Clarification questions

| Question | Contributor's answer |
| --- | --- |
| Which checkout should be used for passing application verification? | Use the latest main as the baseline for the isolated `dev_env_setup` branch. |

## Review

**Status** Approved

**Contributor decision** Approved by Ibrahim on 2026-12-10
