# Develop Sajelly in Docker

**Contributor:** [Ibrahim](https://github.com/HUMANIAM) · **Category:** chore · **Date:** 2026-12-10

## 🌍 Intent

Ibrahim wants to edit Sajelly in VS Code and use Codex on his host while running
backend builds, compilation, startup, debugging and tests in Docker. His host
has limited disk space, and he needs to be able to access files the container
generates.

On 2026-12-12 he added, lightly edited from speech-to-text: "It will be used by contributors, AI and humans, to
develop inside Docker instead of their host machine. It is a human-first
capability to easily develop and contribute without polluting their env."

## 💭 Assumptions

- Contributors work on Linux, macOS, or Windows with Git Bash or WSL, with
  Docker and Docker Compose installed.
- Git runs on the host. The container mounts only `Sajelly/`.

## 🤝 Review

**Status:** Approved on 2026-12-10. The addition of 2026-12-12 and the
assumptions await approval.
