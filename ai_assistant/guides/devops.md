# DevOps — Development, verification and delivery infrastructure

Infrastructure exists to let engineers build, exercise and deliver the software
reliably. It is not a product feature or a reason to introduce another framework.
The [DevOps Engineer](../roles/devops.md) owns the infrastructure; the
[quality-gate guide](quality_gates.md) owns gate usage and approval evidence.

## Start with the engineering experience

Describe what an engineer must be able to do and the failure to prevent before
choosing tools. For example: edit an existing production file, run the same
tests locally and in CI, and know that the tests exercise only the installed
production package. Solve package contents, import isolation, and development
feedback as distinct concerns. Follow the [shared engineering principles](README.md#how-we-work).

- Reuse the language, standard library, existing build tools and test runner.
  Add a dependency or custom automation only when a concrete need remains.
- Own policy in version-controlled project configuration; let the tool
  implement it. Avoid duplicating options across CI, README and local scripts.
- Keep the everyday interface small: install, test, run. Explain non-obvious
  options beside their configuration and document commands in the README.
  The README explains how to use the configuration; it is not its substitute.
- Preserve test helpers, IDs, fixtures and reporting. Do not invent a second
  suite, marker or override to work around an avoidable package layout.

## Development and CI environments

The environments have different purposes, not different behavioral contracts.

| Environment | Purpose | Expected behavior |
| --- | --- | --- |
| Local development | Fast feedback | Use a project-configured editable installation when supported; existing source edits are visible without reinstalling. Respect the package's selected files. |
| CI | Release-quality evidence | Install the built package regularly in a clean environment and exercise it, not the checkout. Use the same tests and quality policy. |
| Deployment | Run the approved deliverable | Define the artifact, target, configuration, permissions, operational verification and recovery when deployment is in scope. Do not assume a deployment pipeline exists. |

For a linked editable install, changing the selected file set, build metadata,
or replacing a linked file can require reinstalling. Document that boundary.
Do not equate an editable install with verification of the released artifact.

## Verify the artifact that will ship

Keep two promises distinct:

- **Package contents:** declare the shipped files in the build configuration.
  Let the build tool enforce that selection. Inspect the built artifact or
  installed distribution for unintended files; do not infer contents from the
  source tree or successful imports. When a linked installation does not list
  source files in its metadata, inspect its effective package tree instead.
  Keep test code outside the production namespace.
- **Application behavior:** configure the runner to import the installed
  application and test helpers separately. Confirm the loaded location and
  report precisely what that check establishes. Measure coverage of the imported
  production package rather than a similarly named checkout directory.

**CI executes engineering capabilities; it does not implement them.** CI
prepares the environment, builds or installs, invokes established tools, and
publishes results. Test assertions and lifecycle logic belong in independently
executable test code and infrastructure, subject to normal quality checks.
Artifact inspection need not start the application. Prefer a single ordinary
test execution; introduce another only for a distinct verification need.

## Verify infrastructure itself

Use the smallest experiment that can distinguish success from a false positive.
For package and import changes, check both intended installation modes, observe
the actual import and coverage paths, change an existing file to verify the
editable feedback loop, and deliberately violate the packaging or import
boundary to check that the guard fails. Reuse existing checks rather than
writing a framework for the experiment.

Record the revision, commands, environment/tool versions, results and limits.
A minimal-package experiment is not a full-project run. A green CI regular
install is not evidence that local editable installation works. If one
contributor cannot execute a check, hand it to another with the environment;
record the gap rather than claim a result. Follow the
[review guide](reviewing.md) for independent review and contributor authority.

## Reference — Sajelly's first infrastructure slice

[PR #142](https://github.com/HUMANIAM/WebAcademy/pull/142) replaced duplicate
test runs and configuration overrides with one isolated pytest invocation.
It introduced strict editable installation through a project requirements file,
kept regular installation in CI, and reused two ordinary package checks for both
modes. See the [merged README](../../README.md#run-the-backend),
[development configuration](../../backend/requirements-dev.txt),
[build and test configuration](../../backend/pyproject.toml) and
[package checks](../../backend/test/test_installed_package.py).

The import check rejects direct checkout imports; it does not prove arbitrary
distribution identity. The package check inspects the exposed package tree.
The [regular-install CI](https://github.com/HUMANIAM/WebAcademy/actions/runs/47492714735)
passed all five gates. The PR records the full Sajelly strict-editable run as
an accepted verification gap, not as a passing result. This example is not a
mandate to use Python or setuptools for every project.
