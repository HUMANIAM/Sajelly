# Sajelly — CI verification report template

**CI Status:** {{OVERALL_STATUS}}

**Commit:** `{{COMMIT_SHA}}`

| Check | Result |
|---|---|
| Integration tests | {{TEST_STATUS}} |
| Coverage | {{COVERAGE_PERCENT}} |
| Lint / Format | {{LINT_STATUS}} |
| Static analysis | {{TYPE_CHECK_STATUS}} |
| Security checks | {{SECURITY_STATUS}} |

### Verification evidence

- [View CI workflow run]({{WORKFLOW_RUN_URL}})
- [Download test and coverage reports]({{ARTIFACT_URL}})

---

### Report contents

- `integration.xml` — Test results (JUnit XML)
- `coverage.xml` — Machine-readable coverage
- `htmlcov/index.html` — Browsable HTML coverage report

**How to inspect:** Download and extract the artifact ZIP, then open `htmlcov/index.html` in a browser.

**Artifact retention:** 14 days after upload.

## Template rules

1. Replace every {{PLACEHOLDER}} with verified information from the actual CI run.
2. Use Passed, Failed, Cancelled, or Skipped as appropriate. Never report success without evidence.
3. Calculate coverage from the generated report; don't guess percentages.
4. Link to the exact CI run and its actual downloadable artifact.
5. If reports are unavailable, say so and omit the invalid download link.
6. Update the existing CI verification comment rather than creating duplicate comments.
7. List only files present in the downloaded artifact; omit HTML instructions when no HTML report was generated.
