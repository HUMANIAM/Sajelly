# Docker development delivery

[Approved intent](intent.md)

| Slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Backend Docker development | Use the existing Compose service to build, run, debug and test the backend with a live checkout and host-owned outputs. | none | Verify dependency reuse, host ownership, installed-package tests, and local-only port exposure. |

This tooling change uses Sajelly's existing packaging and HTTP contracts. It
adds no application API or acceptance scenarios. The existing health and
installed-package tests exercise the backend through its normal boundaries.

The image takes runtime, test and build requirements from the project's
packaging metadata. Setup installs the mounted backend using the editable
installation in `requirements-dev.txt`. The everyday test command runs pytest
against that installation. The project-root CLI runs setup and tests through the same
Compose service. CI checks the regular package installation.

## Verification

On Linux, Docker Compose built and started a clean copy of the PR branch
through a private rootless Podman socket. Both `./sajelly-cli test` and
`./sajelly-cli test back` passed all seven tests with 96.50% coverage,
including after a second setup. The coverage file belonged to the host user.
A temporary failing test returned exit status 1. After stopping the service,
the CLI printed the setup command. Docker Engine required a sudo password
on the verification host.

In the updated rootless Podman image, one editable installation with networking
disabled supported two consecutive `python -I -m pytest` runs. All 42 tests
passed both times with 97.99% coverage.

After the move to `Sajelly/.devcontainer/`, Docker Compose resolved the project
root as both the build context and the mounted workspace. Rootless Podman built
the image there. Running `sh .devcontainer/check-package.sh` from the mounted
project root passed all 42 tests with 97.99% coverage. A host request to
`/api/health` on a temporary loopback port returned `{"status":"ok"}`.

The original backend-folder setup was verified as follows.

| Check | Result |
| --- | --- |
| Compose configuration | Docker Compose resolved one service, the checkout mount, UID/GID build arguments and both loopback bindings. |
| Image and package build | The Dockerfile built using rootless Podman. The resulting image was about 196 MB, and the mounted checkout produced an installable wheel. |
| Compilation and ownership | Bytecode compilation succeeded. The wheel and JUnit report were accessible on the host as UID/GID 1000:1000. |
| Startup and live reload | The container returned HTTP 200 with `{"status":"ok"}`. Updating the host source timestamp triggered a reload and successful restart. |
| Debugging | A Debug Adapter Protocol client attached to debugpy, stopped at the health handler breakpoint, and resumed the request successfully. The VS Code launch JSON parsed. The VS Code UI was not exercised. |
| Existing backend suite | All seven tests passed against a freshly installed wheel. Coverage reached 96.50%. |
| Docker Engine runtime | Passed. Ibrahim ran Docker Compose with sudo. The Docker Engine built the image and started the container, then built the wheel, compiled the source and tests, and ran all seven tests with 96.50% coverage. Zorba independently confirmed HTTP 200, the JUnit totals, and host ownership (1000:1000) of the wheel and report. |

## Internal review

`pyproject.toml` owns dependencies. The image contains dependencies from the
build-time metadata. The mounted checkout owns the source used by Uvicorn and
debugpy. A stale image after editing dependency metadata is resolved by rebuilding with Compose. The package tests check both
the app's import location and the absence of tests in the installed package.

Compose supplies UID/GID to the image build and publishes the app and debugger
on host loopback only. The default UID/GID matched the verification host.
Different non-root IDs are selected through the documented environment
variables. Host-mounted build and test outputs were checked independently of
the container's account name. Startup success was checked with an HTTP request,
and debugger success with a verified breakpoint hit.

## Reviewer handoff

The existing Dev Container required manual dependency installation. This
changeset provides a reusable image and preserves both the host CLI and
VS Code Dev Containers entry points. Review the dependency selection, live
source versus installed-wheel paths, file ownership, and debug port bindings.

Depends On: none

| File | Review note |
| --- | --- |
| `.devcontainer/Dockerfile` | Builds the image from the backend's dependency metadata and maps the development user to the host UID/GID. |
| `.devcontainer/compose.yaml` | Mounts the Sajelly project and runs backend commands from its backend folder. Both published ports bind to host loopback. |
| `.devcontainer/devcontainer.json` | Opens the mounted Sajelly project as the VS Code workspace. |
| `.devcontainer/sajelly-cli` and `sajelly-cli` | Provide the Docker setup and test commands through a project-root symlink. |
| `.dockerignore` | Limits the project build context to backend dependency metadata and the Dockerfile. |
| `.devcontainer/README.md` | Guides contributors from the Sajelly folder through setup and a host-browser health check. |
| `README.md` | Introduces the CLI and shows the expected setup and test output. |
| `ai_assistant/activities/chore/docker-development/intent.md` | Preserves Ibrahim's approved intent and the scope Zorba handed to implementation. |
| `ai_assistant/activities/chore/docker-development/delivery.md` | Records the slice, review focus, evidence and Docker Engine verification limit for maintainers. |
