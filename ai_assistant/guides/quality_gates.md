# Sajelly quality gates

The [Sajelly backend workflow](../../../.github/workflows/sajelly-backend-ci.yml) runs for pull
requests targeting any branch, including a parent PR's branch, and pushes to
`main`. It runs only when `Sajelly/**` or the workflow itself changes. All five
gates run even for documentation changes inside Sajelly. Other projects keep
their existing workflows.

| Gate | What it verifies |
| --- | --- |
| Sajelly tests | Unit and integration tests with at least 90% coverage across production source code |
| Sajelly lint and format | Ruff checks Python source and tests |
| Sajelly static analysis | Strict mypy checks source and tests |
| Sajelly code security | Bandit scans Python source for security issues |
| Sajelly dependency security | pip-audit checks installed application and development dependencies for known vulnerabilities |

JUnit test results (`integration.xml`), coverage XML (`coverage.xml`), and HTML
coverage (`coverage-html/index.html`) are available in the workflow's
`sajelly-test-reports` artifact when generated, including when tests fail.
Download and extract the artifact, then open `coverage-html/index.html` locally.
Reports are retained for 14 days.

## Before approving a contribution

Review all five results for the latest proposed revision. A failed, missing,
cancelled, skipped, or pending gate is not approval evidence. Fix failures and
wait for a fresh successful run before merging. There are no blanket security
exceptions or successful fallbacks for missing tests.

This is a manual review requirement. This workflow does not configure automatic
merge protection.

## Run locally

Use Python 3.11, matching CI and the dev container. From `Sajelly/backend`:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install ".[test,quality]"
.venv/bin/python -m pytest
.venv/bin/python -m ruff check src test
.venv/bin/python -m ruff format --check src test
.venv/bin/python -m mypy
.venv/bin/python -m bandit -c pyproject.toml -r src
.venv/bin/python -m pip list --local --format=freeze --exclude=sajelly > /tmp/sajelly-audit-requirements.txt
.venv/bin/python -m pip_audit --strict --no-deps --disable-pip -r /tmp/sajelly-audit-requirements.txt
```

In the dev container, use `python` instead of `python3.11` when creating the
environment. Commands use Sajelly's installed package, not a parent project's
source or tooling. Dependency auditing needs internet access; an audit error
does not count as a clean security result.

The audit excludes only the local `sajelly` distribution, whose own code is
scanned by Bandit. All installed third-party packages, including development
tools, are audited at their exact versions. An unauditable dependency fails the
strict audit.

## Test scope and coverage

Use unit tests for isolated behavior and integration tests for collaborating
components. Choose scenarios and public interfaces appropriate to the feature,
following the [testing guide](../roles/testing.md).

Mirror the production feature structure under `backend/test/`. Within each
feature's `test/` directory, keep unit test files directly in that directory and
integration test files in its `integration/` subdirectory. For example:

```text
backend/
├── src/notebook_import/
└── test/notebook_import/test/
    ├── test_extraction.py
    └── integration/
        └── test_notebook_import.py
```

Pytest discovers the full test tree. The combined suite must achieve at least
90% coverage across all production Python code under `backend/src/`; the configured
coverage gate fails below this threshold.
