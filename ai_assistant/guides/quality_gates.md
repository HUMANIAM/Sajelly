# Sajelly quality gates

The [Sajelly backend workflow](../../../.github/workflows/sajelly-backend-ci.yml) runs for pull
requests targeting any branch, including a parent PR's branch, and pushes to
`main`. It runs only when `Sajelly/**` or the workflow itself changes. All five
gates run even for documentation changes inside Sajelly. Other projects keep
their existing workflows.

| Gate | What it verifies |
| --- | --- |
| Sajelly tests | HTTP integration tests and at least 90% coverage across production source code |
| Sajelly lint and format | Ruff checks Python source and integration tests |
| Sajelly static analysis | Strict mypy checks source and integration tests |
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

## Health verification

Start the installed application from `Sajelly/backend`:

```bash
.venv/bin/python -m uvicorn src.app:app --host 127.0.0.1 --port 8000
```

In another terminal, request `http://127.0.0.1:8000/api/health`. A successful
response is HTTP `200` with `{"status":"ok"}`. This public endpoint reports
process liveness only. It does not contact a database or AI provider, expose
configuration, or demonstrate that customer and financial features work.

Tests live in `backend/test/integration/` and exercise the complete FastAPI HTTP
application through its test client. Starting Uvicorn as shown above is a separate
manual check. Coverage measures all production Python code under `backend/src/`.
The `notebook_import_design` declarations live in the notebook-import feature
workspace and are outside the runtime source and these backend gates.
Add tests alongside each future implemented capability.
