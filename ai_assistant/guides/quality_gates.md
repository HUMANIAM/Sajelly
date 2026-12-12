# Quality gates

A quality gate is an automated check that every proposed revision must pass before it can be approved. This guide says how engineers use the gates. The project owns what each gate checks; read that in its configuration rather than in a copy here.

## Where the gates are defined

| What | Owned by |
| --- | --- |
| Which gates run, when, and the reports they keep | The backend CI workflow, [`.github/workflows/sajelly-backend-ci.yml`](../../../.github/workflows/sajelly-backend-ci.yml): one job per gate |
| Each tool's rules and thresholds, such as the coverage minimum | The backend's [`pyproject.toml`](../../backend/pyproject.toml) |
| Which test level verifies what, and where it lives | The component's low-level design, such as the backend's [verification section](../../backend/docs/design/README.md#5-verification) |
| The development environment | The [dev container](../../.devcontainer/README.md) |

When a gate changes, change its configuration. Update this guide only when the way engineers use the gates changes.

For development and CI environment setup, installed-package verification and
execution responsibilities, follow the [DevOps guide](devops.md).

## Before approving a contribution

- **The latest revision only:** review every gate for the latest proposed revision.
- **Only a pass is evidence:** a failed, missing, cancelled, skipped or pending gate is not approval evidence.
- **Fix, then rerun:** fix the failure and wait for a fresh successful run before merging.
- **No way around a gate:** there are no blanket security exceptions and no successful fallbacks for missing tests.
- **A skipped test is unverified:** a test skipped for lack of credentials, such as a real-provider test, verifies nothing. Report it as unverified, never as passed.
- **Approval is manual:** the workflow does not block a merge by itself.

## Reading a failure

Open the failed job in the workflow run. Each job prints its tool's own output; a formatter, for example, prints the change it expects. The test job also keeps its reports as a downloadable artifact, as the workflow defines.

## Running the gates locally

Run the tests in Docker with `./sajelly-cli test` from `Sajelly/`, as the [README](../../README.md#get-started) shows. Human and AI contributors both use it, and it installs nothing on the host. The other gates are not yet available locally. A local pipeline that runs them before a contributor publishes is planned, so a failure can be understood with full local context. Until then, CI is the runner of record for them: say so in the PR when a check could not run locally.
