# Sajelly Docker development

Open `backend/` in VS Code on the host. Docker with Compose and access to the
Docker daemon are required. The checkout is mounted at `/workspaces/Sajelly`,
and container commands run as a non-root user with the host's UID and GID.
The image includes Python, the runtime and test dependencies, the Python build
backend, and debugpy.

## Start the container

From `backend/`:

```bash
export HOST_UID="$(id -u)" HOST_GID="$(id -g)"
docker compose -f .devcontainer/compose.yaml up -d --build
alias sajelly='docker compose -f .devcontainer/compose.yaml exec backend'
```

If your account uses `sudo` to access Docker, prefix the Compose command
and the command in the alias with `sudo`. To pass non-default IDs for a
privileged build, use `sudo HOST_UID="$(id -u)" HOST_GID="$(id -g)" docker compose`
with the same Compose arguments.

Set the same IDs in each host terminal before running Compose if your UID or
GID differs from 1000. Rebuild when the dependencies in `pyproject.toml`, the
Dockerfile, or those IDs change. Source edits are visible immediately.

## Run, debug, build, and test

```bash
# Start with live reload. Stop with Ctrl+C.
sajelly python -m uvicorn src.app:app --host 0.0.0.0 --reload

# Build a wheel into the checkout's ignored reports directory.
sajelly python -m pip wheel --no-deps --no-build-isolation --wheel-dir reports/wheels .

# Compile source and tests into the checkout's ignored reports directory.
sajelly python -X pycache_prefix=reports/bytecode -m compileall -q src test

# Build a fresh wheel, install it, and run tests against it.
sajelly sh .devcontainer/check-package.sh
```

The development server responds at `http://127.0.0.1:8000/api/health`.
The package check shares the image's dependencies and accepts pytest
arguments, such as `--junitxml=reports/integration.xml`.

To debug locally, install the **Python Debugger** extension in VS Code. Stop
the reload server and run:

```bash
sajelly python -X frozen_modules=off -m debugpy --listen 0.0.0.0:5678 --wait-for-client \
  -m uvicorn src.app:app --host 0.0.0.0
```

Set a breakpoint and start **Attach to Sajelly in Docker** in VS Code. Send
the health request to hit a breakpoint in the health handler.

To work in VS Code's Dev Containers mode, install **Dev Containers** and
select **Dev Containers: Reopen in Container**. In the container terminal,
run the Python and shell commands above without the `sajelly` prefix.

Stop the container from the host with
`docker compose -f .devcontainer/compose.yaml stop`.

For an SSH checkout, use VS Code **Remote - SSH** to open the remote
`backend/` folder, then select **Dev Containers: Reopen in Container**.
Docker and the checkout must both be on the SSH host, with Docker accessible
to your SSH account.
