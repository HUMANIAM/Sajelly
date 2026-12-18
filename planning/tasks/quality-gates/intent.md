# Sajelly quality gates and health verification

## Intent

Ibrahim wants contributions from other engineers to pass unit and integration
testing with at least 90% production-code coverage, linting, static analysis, and
security checks in GitHub. Sajelly owns its checks and runs them only for Sajelly
changes or changes to its workflow. The health endpoint is the initial tested
foundation; future features choose tests appropriate to their behavior.

## Category

`chore`

## Expected outcome

A dedicated GitHub workflow reports five independent quality gates. A minimal
backend starts and answers its health endpoint. Reviewers check results before
merging; automatic merge blocking is deferred by Ibrahim's decision.

## Scope

Include package setup, the health endpoint, unit and integration testing, local quality
configuration, mechanical cleanup needed for the initial baseline, CI, and
contributor instructions. No database, authentication, frontend, deployment,
financial behavior, or unrelated changes. Preserve the separate
uncommitted user-profile work.

## Completion conditions

- GitHub runs tests, Ruff, strict mypy, Bandit, and dependency auditing.
- Unit and integration tests verify implemented behavior, with combined coverage
  of at least 90% across production source code.
- Missing tests and failed tools do not produce a successful gate.
- Workflow filters include `Sajelly/**` and its own file, excluding unrelated
  project changes. Test and coverage reports are downloadable.
- Verification and remaining review limitations are reported accurately.

## Open questions

No unresolved implementation decisions. GitHub's private-repository plan
restriction prevents automatic merge protection; manual review is the agreed
approach.

## References

- [Engineering activity contract](https://github.com/HUMANIAM/Zorba/blob/main/roles/engineering_activity.md)
- [Backend architecture](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md)
- [Quality-gate instructions](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md)

## Changeset intentions

Review and merge these focused slices in order. Each dependent PR targets its
direct parent's branch so its diff contains only that step.

| Slice | Vertical outcome | Depends on | Reviewer focus |
| --- | --- | --- | --- |
| TASK-012A: Python baseline | Existing design declarations satisfy their style rules | none | Mechanical changes; preserve contracts |
| TASK-012B: Health verification | Installed backend answers its tested health endpoint | TASK-012A | Package setup, HTTP behavior, integration tests |
| TASK-012C: GitHub gates | Five independent Sajelly checks run in GitHub | TASK-012B | Path isolation, failures, reports, stacked PR targets |
| TASK-012D: Contributor guidance | Contributors can run checks and reviewers can assess the stack | TASK-012C | Accurate commands, manual review, liveness limits |

The original PR combined these concerns and was too broad for focused review.
The user requested this split. Keep one coherent review outcome per PR, with
explicit dependencies and verification appropriate to that step.

Merge parents first. If a parent is squash-merged, rebase its child's own commit
onto `main` and retarget the PR before proceeding. Repeat through the stack;
check that each diff still contains only its intended slice. Update descendants
and rerun applicable checks whenever their parent revision changes.

Independent engineering review remains required before merge. Implementation
self-review does not constitute independent approval.

## Initial implementation self-review and verification

The request and source authorize liveness reporting only. Tests target the
installed application built from this checkout; CI installs its own checked-out
revision. The health response is a transport observation, not a readiness or
database snapshot. Returning success without changing state is intentional for
this read-only endpoint.

- Application and tests: five HTTP cases pass; implemented application coverage
  is 100%. The installed Uvicorn server also answers over localhost.
- Failure paths: an intentionally broken installed health response fails the
  actual CI test command; zero collected tests also fails. Both were restored.
- The initial CI slice also checked installed-server startup. The merged workflow
  now verifies HTTP behavior through integration tests; Uvicorn startup remains
  a separate manual check documented in the current quality-gate guide.
- Ruff, formatting, strict mypy, Bandit, dependency consistency, workflow syntax,
  documentation links, and representative positive/negative path filters pass.
- The strict vulnerability audit finds no known vulnerabilities in installed
  third-party packages. Only the first-party package is excluded from the
  dependency inventory; its code is scanned by Bandit.
- Design-declaration edits are mechanical formatting and equivalent Python 3.11
  annotations, without changes to fields, defaults, or protocol behavior. Their
  static checks pass; no new runtime behavior is claimed for these declarations.

Each slice is verified locally. The first two slices do not introduce a Sajelly
workflow; GitHub execution begins with TASK-012C and is checked after publication.
Independent engineering approval and product-feature acceptance remain
outstanding.
