# Test verifier — Notebook Import

Status: future implementation/verification brief; no test evidence exists yet.

- **Scope/files:** proposed `Sajelly/backend/tests/`, `Sajelly/frontend/` tests
  and evidence; execute the [design matrix](../design-verification.md).
- **Inspect first:** [attachment fixtures](../../../../../backend/src/tests/features/attachments/conftest.py),
  [auth cookie tests](../../../../../backend/src/tests/features/auth/test_session_cookie.py).
- **Reuse:** adapt fixture/data-builder patterns locally. Cross-feature helpers
  belong in Sajelly's shared test helpers; feature mocks/fixtures in feature
  `conftest.py`, utilities in `test_helpers.py`, sample builders in `data.py`.
- **Dependencies:** approved design, delivered slice and actual runtime/provider
  access for its claimed evidence. Tests were explicitly requested for implementation.
- **Acceptance:** focused Given/When/Then tests name requirement and scenario IDs;
  PostgreSQL concurrency uses real row locks/connections; final E2E uses real
  storage/auth/ledger/provider and Android, never only mocks or build results.
- **Non-goals:** silent contract changes, fabricated quality thresholds or passing evidence.
- **DoD/self-verification:** record revision, environment, commands/steps, results
  and gaps; trace every requirement to actual test definitions and back, verify
  class/source links and PR dependencies, close findings, and recommend pass or
  block. Use Sajelly's local virtual environment; full gate needs explicit approval.
