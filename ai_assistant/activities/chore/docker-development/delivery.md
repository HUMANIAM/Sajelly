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

1. Start with the seven-test checkout at `b663b2f` and run setup once.
2. Update the mounted backend to `c2d7783` and use the revised CLI. The old
   installation lacks both the new decoder link and PyAV.
3. Run `./sajelly-cli test`, then `./sajelly-cli test back`. Check that both
   runs include the speech tests and that the container ID stays the same.

Both runs passed all 42 tests with 97.99% coverage in the original container
using Docker Compose with rootless Podman. The decoder imported with PyAV
18.1.1 and the removed media module was absent. A separate run with a missing
requirements file exited nonzero before pytest started.

### Earlier checks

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
| `ai_assistant/activities/chore/docker-development/delivery.md` | Records the slice, review focus, evidence and Docker Engine verification limit for maintainers. |
