## 🤝 Contribution

👤 **Author:** [Ibrahim](https://github.com/HUMANIAM)  
<img src="https://github.com/HUMANIAM/Zorba/blob/main/assets/zorba.svg?raw=true" width="20" height="20" alt="🧭"> **Zorba:** [Merer · DevOps Engineer](https://github.com/HUMANIAM/Zorba/blob/main/roles/devops.md)  
⚙️ **Assistant:** [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), continuing work started with [Codex](https://openai.com/codex/)

## 🎯 Why

Contributors, human or AI agent, develop Sajelly in Docker, so nothing but Docker is installed on their machine.

**Intent:** [Develop Sajelly in Docker](intent.md)  
**Task:** [Outcome and Definition of Done](task.md)

## 📦 What

Read from the contributor's first command down to the evidence.

🟢 Introduced · 🟡 Updated · 🔴 Removed

| Capability | Change |
|---|---|
| 🚀 Getting started | **📁 Project**<br>Two commands to set up and test. AI agents use them too and install nothing on the host.<br>🟡 [README.md](../../../README.md#get-started) |
| ⌨️ Sajelly CLI | **📁 Project**<br>`setup dev`, `test`, `run`, `debug` and `down`. Stops when the container serves another checkout. The root script also works where Git checks symlinks out as text.<br>🟢 [sajelly-cli](../../../sajelly-cli)<br>🟢 [.devcontainer/sajelly-cli](../../../.devcontainer/sajelly-cli) |
| 🐳 Dev container | **📁 Project**<br>The image, the Compose service and the Dev Containers entry point, moved from `backend/` to the project root.<br>🟢 [.devcontainer/Dockerfile](../../../.devcontainer/Dockerfile), [compose.yaml](https://github.com/HUMANIAM/Sajelly/blob/b29813f9df2b0d4596a773dcfd6fcd9bd6fe4aa0/.devcontainer/compose.yaml), [devcontainer.json](https://github.com/HUMANIAM/Sajelly/blob/b29813f9df2b0d4596a773dcfd6fcd9bd6fe4aa0/.devcontainer/devcontainer.json)<br>🟢 [.dockerignore](../../../.dockerignore)<br>🔴 [backend/.devcontainer/compose.yaml](https://github.com/HUMANIAM/Sajelly/blob/7cc1cf27c16df8af50548f19c898d248c5e72b07/backend/.devcontainer/compose.yaml), [devcontainer.json](https://github.com/HUMANIAM/Sajelly/blob/7cc1cf27c16df8af50548f19c898d248c5e72b07/backend/.devcontainer/devcontainer.json) |
| 📖 Docker guide | **📁 Project**<br>Everyday commands, the browser check, debugging, Git on the host and the Dev Containers window.<br>🟢 [.devcontainer/README.md](../../../.devcontainer/README.md)<br>🔴 [backend/.devcontainer/README.md](https://github.com/HUMANIAM/Sajelly/blob/7cc1cf27c16df8af50548f19c898d248c5e72b07/backend/.devcontainer/README.md) |
| 🐛 Debugging | **📁 Project**<br>VS Code attaches to `./sajelly-cli debug`. Only this editor file is shared.<br>🟢 [.vscode/launch.json](../../../.vscode/launch.json)<br>🟡 [.gitignore](../../../.gitignore) |
| 🚦 CI | **📁 Project**<br>The `Sajelly dev container` job runs setup, tests and cleanup on every PR.<br>🟡 [.github/workflows/sajelly-backend-ci.yml](../../../.github/workflows/sajelly-backend-ci.yml) |
| 🔗 Quality gates | **🤖 AI assistant**<br>The test gate runs locally through the CLI.<br>🟡 [guides/quality_gates.md](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md#running-the-gates-locally) |
| 🧪 Verification | **🤖 AI assistant**<br>The evidence so far, the checks still to run and how to rerun them.<br>🟢 [verification.md](verification.md) |

**Depends on:** none.

## ❓ Open questions

| Question | Ask whom? | Answer |
|---|---|---|
| The [intent](intent.md) adds your words of 2026-12-12 and two assumptions: supported hosts, and Git on the host. Do they say what you want? Recommendation: approve. | Contributor | |
| The [task](task.md) turns the completion conditions approved on 2026-12-10 into its Definition of Done, with the promises from review cycle 1. Do you agree? Recommendation: approve. | Contributor | |
| GitHub Actions starts no job: "recent account payments have failed or your spending limit needs to be increased". Can the account's billing be fixed? Until then, no Docker check runs. | Contributor | |
| The branch `chore/dev_env_setup` doesn't follow `<activity>/<component>/<short-name>`. Rename it to `chore/sajelly/docker-development`? GitHub keeps the PR; other checkouts must track the new name. Recommendation: rename before merging. | Contributor | |

## 🔍 Self-review

I assessed the whole changeset against main, depth first: intent and task, then the evidence, the image and service, the CLI, and last the guides and their effect on unchanged files.

- ⚪ Intent and task agreed: the intent was approved on 2026-12-10; its addition, its assumptions and the task await approval.
- ✅ Human and AI contributors are told to use the CLI and install nothing on the host. No other document tells them to install on the host.
- ✅ The image creates a virtual environment. After Compose mounts the checkout, the CLI and VS Code use `requirements-dev.txt` to install the backend, test dependencies and debugpy.
- ⚪ debugpy has no version bound and isn't declared in `pyproject.toml`, so the dependency audit doesn't see it.
- ✅ The root script passes its arguments on Windows with symlinks checked out as text ([evidence](verification.md#review-cycle-1-2026-12-12)).
- ✅ The checkout check allows this checkout and refuses another, against a fake `docker` ([evidence](verification.md#review-cycle-1-2026-12-12)).
- ⚪ Setup, tests, `run`, `debug`, `down`, file ownership and the second-clone check have not run with Docker in this revision: GitHub Actions is blocked. [Rerun steps](verification.md#review-cycle-1-2026-12-12).
- ⚪ Unverified risks: Ctrl+C may not stop `run` or `debug` in the default Git Bash window on Windows; Docker Desktop on macOS and Windows has no runner; a Dev Containers window needs the Python extension installed by hand before debugging.
- ✅ The `Sajelly dev container` job runs the tests a second time on purpose: it proves the contributor's commands, while `Sajelly tests` proves the installed package.
- ✅ All nine findings of review cycle 1 answered in their threads.
- ⚪ Contribution guide followed, with two exceptions: the branch name (open question), and a rebase under review at the contributor's request, where the [Git guide](https://github.com/HUMANIAM/Zorba/blob/main/contribution/git.md#-update-the-base) says to merge. Links were refreshed after the push.
- ⚪ Scope: the commit that ignores local worktrees is a separate small outcome, and milestone EPIC-002 is the voice-entry backend. Both are open to your call.
- ⚪ Quality gates pending for the published revision.

## 🚦 Quality gates

[Quality gate contract](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md). Last observed revision: no job started, because GitHub reported failed account payments. Current gates appear in the published PR.

## 🔗 Review

[PR #150](https://github.com/HUMANIAM/Sajelly/commit/8cb3e6c4d31e1844188c3b26a5e7c3bb21e14a49) · Review cycle 1

Sign-off: [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) (Zorba, DevOps Engineer)
