# Quality gates

A quality gate is an automated check that every proposed revision must pass before it can be approved. This guide says how engineers use the gates. The project owns what each gate checks; read that in its configuration rather than in a copy here.

## Where the gates are defined

| What | Owned by |
| --- | --- |
| Which gates run, when, and the reports they keep | The backend CI workflow, [`.github/workflows/sajelly-backend-ci.yml`](../../../.github/workflows/sajelly-backend-ci.yml): one job per gate |
| Each tool's rules and thresholds, such as the coverage minimum | The backend's [`pyproject.toml`](../../backend/pyproject.toml) |
| Which test level verifies what, and where it lives | The component's low-level design, such as the backend's [verification section](../../backend/docs/design/README.md#5-verification) |
| The development environment | The [dev container](../../backend/.devcontainer/README.md) |

When a gate changes, change its configuration. Update this guide only when the way engineers use the gates changes.

## Verify the artifact that will ship

Keep the two verification concerns separate:

- **Package contents:** declare the shipped packages and exclusions in the build
  configuration. Let the build tool enforce that policy and verify the actual
  artifact or installed distribution's file manifest. Do not infer the contents
  from the checkout or from a successful import.
- **Application behavior:** install the deliverable non-editably in a clean
  environment and configure the test runner to exercise that installed copy.
  Keep test discovery and test-helper imports separate from production imports.
  Confirm the actual loaded module belongs to the installed distribution, and
  measure coverage of the imported production package.

Prefer one ordinary test suite against the installed application, with existing
test cases, fixtures, metadata and reporting. Add a separate execution mode only
when a distinct verification need justifies it. Do not use a second smoke suite
or configuration overrides merely to compensate for mixing test helpers with
production packages.

**CI executes engineering capabilities; it does not implement them.** CI prepares
the environment, builds or installs, invokes the established tools and publishes
results. Test assertions and lifecycle logic belong in independently executable
test code and infrastructure, subject to the same lint, type and reporting
checks. Build-artifact inspection belongs to build verification; it need not
start the application. Prefer a simple locally reproducible command and keep
tool configuration in its owning artifact. Give non-obvious options a short
comment explaining their purpose, not a restatement of the option name.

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

Not yet available. A local pipeline that runs the same gates before a contributor publishes is planned, so a failure can be understood with full local context. Until then, CI is the runner of record: say so in the PR when a check could not run locally.
