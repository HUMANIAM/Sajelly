# Notebook Import — implementation decisions

Date: 2026-11-06. Work: `TASK-002-resolve-import-readiness` and
`TASK-003-design-notebook-import`. Design is proposed for contributor review; this
record does not claim a GitHub approval, authorized merge, or implemented code.

## Contributor decisions

The engineer instructed: “implement the epic”, then answered the two readiness
questions explicitly:

| Decision | Engineer's answer | Delivery consequence |
| --- | --- | --- |
| Include the missing runtime, access, customer, and ledger foundation | “Include the minimal import foundation” | Deliver only the foundation needed by import, in separate dependent PRs. No full voice application, dashboard, or release-order change is added. |
| Confirmation for an imported entry | “Reviewer confirmation is sufficient for imports” | An authorized reviewer explicitly confirms each exact current entry. Spoken confirmation is not required for imports; conversational ledger-user changes retain their spoken-confirmation rule. |

These decisions remove the previously excluded prerequisite-scope and
confirmation-modality blockers. They authorize continuing beyond the planning
proposal; they do not waive the agreed design-review or merge gates.

## Technical choices proposed for design review

- Keep one independent Sajelly FastAPI/SQLModel backend and a separate SQLite
  database container, preserving the existing architecture. Local test doubles
  cannot prove SQLite concurrency behavior.
- Use provisioned username/password accounts with Argon2 password hashing,
  server-persisted opaque sessions, and explicit contributor/reviewer/admin
  responsibilities. No public registration, shared academy roles, default
  credentials, developer authentication bypass, or public source-image route.
- Keep source images private and durable. Inspect authorization on each image,
  import, candidate, and financial operation, including after role revocation.
- Store money with exact decimal/minor-unit semantics, never floating-point
  financial calculations. The Ledger Service validates and commits history.
- Bind reviewer confirmation to candidate ID, current version, resolved customer,
  reviewed values, and reviewer identity. Persist the decision and ledger result
  atomically; concurrent/replayed requests cannot create another entry.
- A normalized candidate can represent the approved DATA-001 information and
  FIN-003 opening balances, with unknown extraction values left unknown.
  Purchases/payments use their existing financial rules when explicitly reviewed.
  This is a proposed internal interchange, not a frozen notebook transcription
  format inferred from nonexistent samples.

## Remaining acceptance gates

No representative notebook photographs or expected transcriptions are present.
Do not claim extraction accuracy, fix a notebook-specific format, or finalize
real-provider acceptance until samples have been inspected. Provider choice,
credentials, measured quality/latency criteria, device criteria, and image
retention/access limits must be recorded before their relevant acceptance gate.

Core runtime, exact-state review, and ledger behavior can be designed against
the existing requirements; synthetic fixtures must be labelled synthetic. Real
photo → provider → review → ledger verification remains pending those inputs.
No artificial OCR success or mocked-ledger E2E result satisfies the epic DoD.

The dependent PRs contain typed low-level contracts, class/sequence diagrams,
verification allocation and the relevant layer owner briefs. See the
[review-slice plan](../TASK-001-plan-notebook-import/execution-plan.md#design-review-slices). Implementation begins after that separate design is reviewed, with
requirements, diagrams, tasks, tests, commits, and dependent PRs kept traceable.
