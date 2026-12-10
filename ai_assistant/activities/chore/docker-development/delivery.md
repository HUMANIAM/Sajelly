# Docker development delivery

[Approved intent](intent.md)

| Slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Backend Docker development | Use the existing Compose service to build, run, debug and test the backend with a live checkout and host-owned outputs. | none | Verify dependency reuse, host ownership, installed-package tests, and local-only port exposure. |

This tooling change uses Sajelly's existing packaging and HTTP contracts. It
adds no application API or acceptance scenarios. The existing health and
installed-package tests exercise the backend through its normal boundaries.

The image will take runtime, test and build requirements from the project's
packaging metadata. Running and debugging will import the mounted source.
Verification will build and install a fresh wheel in a temporary environment
that shares the image's dependencies, then run the existing suite in isolated
mode. This preserves the installed-package assertion and avoids stale source
or a second copy of the dependencies.

## Verification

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
debugpy. The package check takes a fresh source copy for each run and tests the
installed wheel through isolated Python. A stale image after editing dependency
metadata is resolved by rebuilding with Compose. The package tests check both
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
| `backend/.devcontainer/Dockerfile` | Installs packaging-declared dependencies and debugpy for container users. Uses a slim Python base and maps the development user to a non-root host UID/GID. |
| `backend/.devcontainer/compose.yaml` | Lets host Compose and VS Code use one service with live source, the configured IDs, and local-only ports. The host ports must be available. |
| `backend/.devcontainer/check-package.sh` | Lets developers test a fresh installed wheel while sharing image dependencies. Runs from the backend directory, where the packaging inputs are `pyproject.toml` and `src/`. |
| `backend/.dockerignore` | Limits the Compose build context to dependency metadata and the Dockerfile. Source is supplied by the bind mount. |
| `backend/.vscode/launch.json` | Lets host VS Code attach to debugpy and resolve breakpoint paths. The opened workspace is the backend directory. |
| `backend/.gitignore` | Allows the shared launch file to be tracked while excluding local VS Code settings. Mechanical support for the attach configuration. |
| `backend/.devcontainer/README.md` | Gives developers the Docker commands, rebuild triggers, and debugging steps. Assumes a working Docker daemon and a host terminal opened in the backend directory. |
| `README.md` | Links developers to the Docker guide alongside the existing backend instructions. |
| `ai_assistant/activities/chore/docker-development/intent.md` | Preserves Ibrahim's approved intent and the scope Zorba handed to implementation. |
| `ai_assistant/activities/chore/docker-development/delivery.md` | Records the slice, review focus, evidence and Docker Engine verification limit for maintainers. |
