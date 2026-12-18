# Develop Sajelly in Docker

| | |
|---|---|
| 👤 Contributor | [Ibrahim](https://github.com/HUMANIAM) |
| 📅 Created | 2026-12-12 |
| 🚦 Status | 🔎 In review |
| 🎯 Epic | [EPIC-002: Interaction layer](https://github.com/HUMANIAM/Sajelly/blob/f37a048427ed01876650e2961eecf95c6c665741/product-backlog/epics/EPIC-002-interaction-layer/README.md) |
| 🔗 Depends on | None |
| 📦 PR | [#150](https://github.com/HUMANIAM/Sajelly/commit/8cb3e6c4d31e1844188c3b26a5e7c3bb21e14a49) |

## 🎯 Outcome

Contributors, human or AI agent, develop the Sajelly backend in Docker, as the [intent](intent.md) asks. From `Sajelly/`, one command, `./sajelly-cli`, sets up the container and tests, runs, debugs and removes it. Nothing but Docker is installed on the host. The [Docker development guide](../../../.devcontainer/README.md) explains its use.

## ✅ Definition of Done

- [ ] From `Sajelly/`, `./sajelly-cli setup dev` prepares the container and `./sajelly-cli test` shows the test result, also after a pull.
- [ ] Contributors can start, debug and remove the backend in Docker.
- [ ] Source edits reach the container immediately, and files it writes belong to the contributor.
- [ ] No command uses a container that serves another checkout.
- [ ] The commands work from Linux, macOS, and Windows with Git Bash or WSL.
- [x] The container installs development and test dependencies from the mounted checkout with pip caching disabled.
- [ ] CI runs the contributor workflow on every PR.
- [x] Human and AI contributors are told to use the CLI and not to install on the host.
- [ ] Intent and task agreed.
- [ ] Expected outcome delivered and verified.
- [x] Self-review completed.
- [ ] [Contribution guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/README.md) followed.
- [ ] Applicable [quality gates](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md) passed.
- [ ] Review findings resolved.
- [ ] Contribution accepted.
