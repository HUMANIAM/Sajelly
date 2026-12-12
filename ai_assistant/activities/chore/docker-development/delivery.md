# Docker development delivery

[Approved intent](intent.md)

| Slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Backend Docker development | Use the existing Compose service to build, run, debug and test the backend with a live checkout and host-owned outputs. | none | Verify dependency reuse, host ownership, installed-package tests, and local-only port exposure. |

This tooling change uses Sajelly's existing packaging and HTTP contracts. It
adds no application API or acceptance scenarios. The existing health and
installed-package tests exercise the backend through its normal boundaries.

Setup builds the image and starts the Compose service. Both setup and testing
install the mounted backend from `requirements-dev.txt`. This refreshes links
to Python modules and lets pip reuse dependencies that still meet the current
requirements. CI checks a regular package installation.

## Verification

### Regression check after a pull

The same regression check ran twice, once with Docker Engine and once
with rootless Podman. Both runs used Docker Compose and temporary host ports.

| Step | Result in each run |
| --- | --- |
| In a temporary checkout, use the current CLI to set up the backend from `b663b2f`. Run `./sajelly-cli test`. | 7 tests passed with 96.50% coverage. |
| Update the mounted backend to `c2d7783`. Temporarily comment out only the `install_backend` call inside `test_backend` and rerun the tests. | Collection failed in five modules. Four could not import `src.speech_entry.audio_decoder` and one could not import `av`. |
| Restore that call and rerun `./sajelly-cli test` in the same container. | All 42 tests passed with 97.99% coverage. |

The Podman run also confirmed the container ID stayed the same throughout
the upgrade. The CLI refreshed the editable installation and installed PyAV
without rebuilding the image.

### Other checks

- `./sajelly-cli test back` also passed all 42 tests with 97.99% coverage.
- A missing requirements file stopped the CLI before pytest started. A
  deliberately failing test returned exit status 1. With the service stopped,
  the CLI printed the setup command.
- The host user owned the coverage file. Earlier checks also verified HTTP 200
  at `/api/health`, live reload and a debugger breakpoint.

## Internal review

The mounted checkout owns the current source and dependency metadata.
The running container can still have links from an older checkout. A clean
build missed this failure, so verification now includes an upgrade in place.
The package tests check the app's import location and the absence of tests
in the installed package.

Compose supplies UID/GID to the image build and publishes the app and debugger
on host loopback only. The default UID/GID matched the verification host.
Different non-root IDs are selected through the documented environment
variables. Host-mounted build and test outputs were checked independently of
the container's account name. Startup success was checked with an HTTP request,
and debugger success with a verified breakpoint hit.

## Reviewer handoff

The existing Dev Container required manual dependency installation. This
changeset provides a reusable image and preserves both the host CLI and
VS Code Dev Containers entry points. Review how the CLI refreshes the installed
package after a pull, handles installation failures and preserves file ownership.

Depends On: none

| File | Review note |
| --- | --- |
| `.devcontainer/Dockerfile` | Builds the image from the backend's dependency metadata and maps the development user to the host UID/GID. |
| `.devcontainer/compose.yaml` | Mounts the Sajelly project and runs backend commands from its backend folder. Both published ports bind to host loopback. |
| `.devcontainer/devcontainer.json` | Opens the mounted Sajelly project as the VS Code workspace. |
| `.devcontainer/sajelly-cli` and `sajelly-cli` | Provide the Docker setup and test commands through a project-root symlink. |
| `.dockerignore` | Limits the project build context to backend dependency metadata and the Dockerfile. |
| `.gitignore` | Keeps nested contributor worktrees local. |
| `backend/.devcontainer/` | Retires the old backend-only entry point after moving the workspace to the project root. |
| `ai_assistant/guides/quality_gates.md` | Points engineers to the relocated Docker guide. |
| `.devcontainer/README.md` | Guides contributors from the Sajelly folder through setup and a host-browser health check. |
| `README.md` | Introduces the CLI and shows the expected setup and test output. |
| `ai_assistant/activities/chore/docker-development/intent.md` | Preserves Ibrahim's approved intent and the scope Zorba handed to implementation. |
| `ai_assistant/activities/chore/docker-development/delivery.md` | Records the upgrade regression check and reviewer handoff. |
