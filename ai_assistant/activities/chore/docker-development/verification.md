# 🧪 Docker development verification

Evidence for the [task](task.md)'s Definition of Done, newest first. The [handover](handover.md) summarizes it. Earlier evidence stays as it was recorded, against its own revisions.

## Review cycle 1 (2026-12-12)

| Check | Where | Result |
| --- | --- | --- |
| `./sajelly-cli setup dev` passes its arguments through the root script when Git checks symlinks out as text | Windows 11, Git Bash, `core.symlinks=false`, no Docker | ✅ `--help` exits 0; `test front` and `setup dev` reach their commands |
| The checkout guard, against a fake `docker` that mounts a chosen folder | Windows 11, Git Bash | ✅ This checkout: tests run. Another checkout: `test` and `debug` stop with exit 1. Stopped container: setup hint, exit 1. No marker file left |
| Setup, tests, file ownership, the guard with a second clone, `run` with live reload, a breakpoint hit through the `launch.json` mapping, and `down` | Linux with Docker, in the [experiment run](https://github.com/HUMANIAM/WebAcademy/actions/runs/48980875136) | ⏳ Not run: GitHub Actions refused to start jobs because of the account's billing |
| The same flow on every PR | The `Sajelly dev container` CI job | ⏳ Waiting for GitHub Actions |

**Gaps.** The cycle 1 changes have not yet run with Docker. Docker Desktop on
macOS and Windows is not verified: GitHub has no runner for it. The macOS
bash 3.2 check is in the same experiment run.

**Rerun.** Once Actions can start jobs, push the branch `experiment/dev-env-checks`,
rebased onto the PR head, and record its results here. To check by hand on a
host with Docker, from `Sajelly/`:

```sh
./sajelly-cli setup dev && ./sajelly-cli test   # expect "passed"
cp -a .. /tmp/second && /tmp/second/Sajelly/sajelly-cli test; echo $?   # expect 1
./sajelly-cli debug   # attach from VS Code and stop at backend/src/app.py:18
./sajelly-cli down
```

## Before review (2026-12-10)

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
