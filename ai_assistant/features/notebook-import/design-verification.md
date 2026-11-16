# Notebook Import — design verification contract

Status: Phase 2 design; typed declarations exist, but no tests or runtime behavior are implemented.
All test names and module paths below are proposed implementation targets, not
links to existing definitions. The [requirement matrix](../../../product-backlog/epics/EPIC-001-notebook-import/traceability.md)
owns requirement meanings and scenario IDs; this document allocates their proof.

The human-approved import confirmation is an explicit authorized reviewer's
per-entry action. Spoken ledger-user confirmation is not additionally required
for this import path. The stored decision must still bind reviewer identity,
candidate version, customer ID, and the exact immutable entry snapshot.
The confirmation request supplies the candidate ID and expected version; the
server reads the customer and snapshot from that version, rather than trusting
an independently submitted confirmation payload. A replay must match the stored
reviewer's original confirmation version and committed result.

## V-model allocation and future test matrix

Unit tests prove local invariants; component tests cross each real subsystem's
boundary; integration tests use real PostgreSQL, private storage, and session
authorization; system tests prove the stakeholder flow on Android/browser.
Provider doubles are permitted for deterministic failure tests but cannot prove
handwriting extraction quality or replace the real final provider path.

F2 proves only foundational customer identity, stored-history arithmetic and
PostgreSQL locking primitives. Candidate-bound reviewer authorization, atomic
decision/entry/status mutation and exact replay are P6 proofs; passing F2 does
not establish real import readiness. No public unconfirmed ledger-write route
is introduced to make foundation tests pass.

| Planned test/scenario | Requirement IDs | Level / proposed owner | Observable proof |
| --- | --- | --- | --- |
| `test_login_session_and_revocation` / NI-V-002, NI-V-013 | SYS-002, SYS-003 | Component + integration / AuthService, AuthRepository | Provisioned credentials create a durable session; wrong passwords, missing/expired/revoked sessions and removed roles cannot read or mutate records. No default account or fallback authorization. |
| `test_cookie_origin_and_request_protection` / NI-V-002, NI-V-013 | SYS-003 | HTTP integration / auth routes | HttpOnly session cookie, production Secure transport and approved SameSite/origin/CSRF policy; an attacker origin cannot trigger authenticated import mutation. Cookie/token/password values never appear in logs. |
| `test_role_and_image_access_matrix` / NI-V-002, NI-V-013 | SYS-003, DATA-006 | Integration / AuthService, ImportService, ImageStorage | Contributor/reviewer/admin permissions apply to direct requests, private image reads and mutations; unrelated identifiers reveal no protected records. Role revocation after page load is rechecked at mutation time. |
| `test_camera_submit_cancel_and_denial` / NI-V-001 | UX-006, SYS-001, IMG-001 | System / client intake | Android capture and file selection reach reviewer delivery; cancel, permission denial and network failure do not show delivery success or replace the simple main screen with administration. |
| `test_image_validation_and_compensation` / NI-V-011 | IMG-001, SYS-003, DATA-006 | Component + integration / ImportService, ImageStorage | Enforce configured content/byte limits and storage confinement; malformed/oversized input writes no import. A known metadata rollback deletes only the new unreferenced file. An unknown metadata commit outcome first reconciles by submission key and never deletes a potentially committed image; replay retains the committed source. |
| `test_untrusted_extraction_is_not_ledger_data` / NI-V-003 | IMG-002, FIN-003, DATA-006 | Component + integration / ImageAdapter, ImportService | Candidate output remains unreviewed and associated with its original photo; zero ledger entries exist before reviewer confirmation. |
| `test_partial_empty_and_failed_extraction` / NI-V-004 | IMG-002, IMG-005, AG-006 | Unit + component / ImageAdapter, ImportService | Null or unknown fields stay unknown; empty, malformed, late or failed provider responses expose uncertainty/failure, never invented names, amounts, dates or approved records. |
| `test_extraction_lease_expiry_and_late_publication` / NI-V-004, NI-V-011 | IMG-002, IMG-005, AG-006 | PostgreSQL integration / ImportService, ImportRepository | After reservation, interrupt source read/provider call/process, expire the attempt lease and safely retry before publication. A late result from an expired/replaced lease cannot publish candidates, overwrite failure/evidence, or become current. Valid publication requires the current unexpired token/version. |
| `test_ready_results_and_reviewed_state_cannot_be_reset` / NI-V-004, NI-V-006 | IMG-002, IMG-003, IMG-004, SAFE-005 | Integration / ImportService, ReviewService | Ready results, including zero candidates, reject re-extraction. Retried or late attempts never reset edited/rejected/imported candidates or prior decisions. A post-reservation failure records its safe outcome without replacing an already published snapshot or manufacturing financial success. |
| `test_extraction_uncertainty_and_failure_evidence_persist` / NI-V-004, NI-V-009, NI-V-012 | IMG-005, IMG-006, DATA-006 | Component + restart integration / ImportRepository, review client | Map transport ExtractionResult.uncertainty to persisted ExtractionAttempt.result_uncertainty; persist bounded sanitized warnings and safe failure outcome atomically with attempt status. After restart and zero/partial results, ImportView/ExtractionView exposes the current attempt's stored uncertainty/warnings; no mutable duplicate photo summary or raw provider failure payload substitutes for evidence. |
| `test_individual_correction_rejection_and_omission` / NI-V-005, NI-V-009 | IMG-003, IMG-005, IMG-006 | Component + system / ReviewService, review client | Correct/reject one candidate independently; compare the full source with all proposals, including zero proposals and a known omitted entry. No automatic omission-detection claim. |
| `test_confirmation_binds_current_snapshot` / NI-V-006 | IMG-004, SAFE-002, SAFE-003, SAFE-004, SAFE-005, SAFE-008 | Unit + integration / ReviewService, LedgerService | Omitted/empty version, wrong candidate/photo context, stale version, changed customer/amount/type/details, rejected state and unresolved customer cannot save. Unexpected confirmation payload fields cannot replace the server's snapshot. Decision inputs contain every field later used by mutation. |
| `test_one_confirmed_entry_with_source_evidence` / NI-V-007; T-005 | IMG-003, IMG-004, DATA-001, DATA-006, SAFE-007 | Integration / LedgerService, LedgerRepository | Only the selected confirmed candidate becomes one durable ledger entry; review decision, actor/version/snapshot and original-image linkage commit together. Other candidates remain unchanged. |
| `test_foundation_customer_history_and_lock_primitives` / NI-V-010 | CUS-004, CUS-006, DATA-002, DATA-003 | PostgreSQL integration / F2 LedgerRepository | Provision distinct existing customer identities and test internal history arithmetic/rollback and customer-row locking with isolated synthetic fixtures. Show one connection serializes behind another. This proves foundations only, without claiming candidate confirmation, import provenance, production write authorization or replay. |
| `test_opening_balance_without_invented_history` / NI-V-010 | FIN-003, DATA-001, DATA-002, DATA-003, AG-006 | Unit + integration / LedgerService | An explicitly reviewed amount-owed-only record becomes an opening balance. Stored history alone derives the balance; no synthetic past purchases/payments are inserted. |
| `test_customer_and_entry_type_rules` / NI-V-010 | CUS-004, CUS-006, FIN-001, FIN-002, FIN-004, SAFE-008 | Unit + integration / LedgerService | Distinct customers stay distinct; no name-based auto-merge. Reviewed purchase/payment types apply the approved ledger arithmetic; overpayment is rejected without creating credit. Extracted types remain unknown until explicit review resolves them. |
| `test_duplicate_confirm_and_customer_locking` / NI-V-008, NI-V-010 | SAFE-006, SAFE-008, FIN-004 | PostgreSQL integration / P6 LedgerService, LedgerRepository | Two concurrent confirmations of one candidate yield one entry; two payment candidates against the same customer serialize balance checks and cannot both spend the same outstanding balance. Use real row locks and distinct connections; foundational F2 lock tests cannot replace this candidate-bound proof. |
| `test_atomic_confirm_rollback_and_verified_replay` / NI-V-008, NI-V-011 | IMG-004, SAFE-005, SAFE-006, SAFE-007, DATA-006 | PostgreSQL integration / P6 LedgerService | Fail before commit and assert no partial decision/ledger/status mutation. Lose the response after commit, repeat the same exact confirmation and recover the existing durable outcome. A different payload cannot reuse that success. This requires the actual candidate, reviewer decision and entry, not an F2 placeholder. |
| `test_history_and_source_survive_restart` / NI-V-012 | DATA-002, DATA-004, DATA-005, DATA-006, SAFE-007 | Integration / LedgerRepository, ImageStorage | Restart across review and after commit; original image, decisions, and ledger history remain authorized and retrievable. Confirmed candidates/history cannot be rewritten or deleted through review operations. |
| `test_reconciliation_uses_durable_result` / NI-V-011, NI-V-012 | IMG-003, IMG-004, SAFE-006, SAFE-007 | Component + system / import client, ImportService | Reload, reconnect or lost response refreshes canonical state; mixed imported/rejected/pending outcomes remain distinct. No success cue comes solely from a local optimistic flag. |
| `test_real_sample_provider_evaluation` / NI-V-014 | IMG-002, IMG-005, AG-006 | Provider evaluation / ImageAdapter | Compare approved redacted notebook samples with agreed expected fields and uncertainty. Record actual quality/latency and failures against approved targets; synthetic fixtures alone cannot pass this gate. |
| `test_android_notebook_import_end_to_end` / NI-V-015 | IMG-001, IMG-002, IMG-003, IMG-004, IMG-005, IMG-006, DATA-006, UX-006, SYS-001, SYS-003 | System / verifier | Real authorized contributor → real provider extraction → separate review/correction/rejection → one real Ledger Service commit → original-image inspection, with a database-backed assertion and Android evidence. |

## Risk permutations required before sign-off

- Authority: missing session, expired/revoked session, insufficient role, role
  revoked during open review; image/candidate/customer IDs outside permitted access.
- Input: omitted versus explicit null versus empty text; zero/negative/nonfinite
  amounts; unknown type/customer/date; partial/empty/malformed provider output.
- Time: candidate correction or rejection after render, two reviewer tabs,
  simultaneous payments, duplicate confirmation, provider late response, expired
  extraction lease, replacement attempt, ready-zero result and restart.
- Failure: photo upload succeeds then DB fails; extraction fails after intake;
  attempt reservation commits then source read/provider call/process fails;
  confirmation rolls back; commit succeeds but response is lost; image read fails.
- Success: every newly imported outcome has a real committed entry; replay success
  verifies the same stored snapshot. No helper may authorize a mutation with less
  state than the mutation uses; all negative cases assert durable non-mutation.

## Nonfunctional gates and remaining decisions

| Concern | Design requirement and evidence gate |
| --- | --- |
| Privacy/access | Provisioned password authentication, server-persisted opaque sessions, current roles, private image delivery, confined storage keys, no credentials/financial payloads in routine logs. Verify failures and access revocation through direct requests. |
| Integrity/durability | PostgreSQL constraints plus candidate-before-customer locking; review decision and ledger mutation share one commit. Unique candidate-to-ledger relation prevents duplicates; balances derive from history. Restart and response-loss tests are required. |
| Usability | Simple Android camera entry, separate review workspace, keyboard-accessible controls, visible uncertainty, image comparison and truthful progress/outcome states. Verify actual runtime behavior, not screenshots alone. |
| Limits/recovery | Upload size/types, extraction timeout, session lifetime, login throttling, retention/backup and operator recovery settings must be explicit, documented and tested before their implementation PR is approved. Never silently use unlimited or permissive defaults. |
| Quality/performance | Real notebook samples, provider selection and measured extraction/latency criteria remain unresolved. Nullable normalized fields are a safe technical envelope, not a claim about real notebook formats. Their absence blocks real extraction-quality and final E2E sign-off. |

## Evidence and traceability handoff

Proposed backend tests live under `Sajelly/backend/tests/`; client tests and
browser evidence live under `Sajelly/frontend/`. Shared fixtures/data belong to
their owning feature directories; no new test code is part of this design PR.
Implementation must replace each planned test label with an actual repository
definition link, record requirement/scenario IDs in test code, and link relevant
design element IDs from implemented classes/modules. Diagrams link the existing design-only declarations; implementing slices must add
links to actual runtime classes without equating contract existence with behavior. Tasks and PRs link those same items.

Each run records commit, environment, command or manual steps, fixture/sample
identity, pass/fail and gaps. The final verifier audits both directions and the
PR dependency graph. Run tooling inside Sajelly's own virtual environment once
implemented; the existing Academy environment does not make Sajelly runnable.
The approval-controlled full gate is not authorized by this design document.
