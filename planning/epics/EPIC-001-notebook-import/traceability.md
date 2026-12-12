# Notebook Import — Traceability and verification plan

Status: Phase 2 design proposal. Every `NI-V-*` item below is a **planned verification
scenario**, not an existing test or a passing result. No Sajelly application,
test suite, or source-code class is delivered by this readiness PR. The dependent
verification-design slice allocates planned test names and class responsibilities.
See the [design review slices](../../../ai_assistant/features/notebook-import/execution-plan.md#design-review-slices).

## Source and scope

- [System requirements](../../../docs/system_requirements.md) own requirement
  meanings; [product definition](../../../docs/product_definition.md) owns scope.
- [Backend architecture](../../../backend/docs/architecture/README.md), Flow D,
  owns component boundaries. `AD-04` separates the Image Adapter from providers;
  `AD-07` preserves durable state; `AD-08` reserves financial validation and
  commits for the Ledger Service; `AD-09` keeps import in the same backend.
- [Tasks](tasks.md) own delivery work. PR slots are maintained in the
  [execution plan](../../../ai_assistant/features/notebook-import/execution-plan.md).
- Import remains a later slice. This plan does not add imports to the first
  read-only release, build an accounting dashboard, or introduce offline mode.

## Requirement coverage

Each row maps a requirement to its feature, implementation task, PR slot, and
planned evidence. `TASK-009` / P8 runs the combined acceptance flow and audits
every row; earlier implementation PRs must include their own focused tests.

| Requirement | Applicability and acceptance obligation | Feature / tasks / PR slots | Planned scenarios |
| --- | --- | --- | --- |
| IMG-001 | Taken or selected photo reaches a permitted import reviewer; cancellation or failed upload never reports delivery. | FEAT-001 / TASK-004 / P3 | NI-V-001, NI-V-002, NI-V-013 |
| IMG-002 | Extract customer and financial candidates without creating confirmed financial records. | FEAT-001 / TASK-005 / P4 | NI-V-003, NI-V-004 |
| IMG-003 | Review, correct, accept, or reject each entry independently. | FEAT-002 / TASK-006 / P5 | NI-V-005, NI-V-006 |
| IMG-004 | Only the exact individually confirmed entry may be stored as a financial entry. | FEAT-003 / TASK-007 / P6 | NI-V-006, NI-V-007, NI-V-008 |
| IMG-005 | Expose unreadable or ambiguous information; never invent a name or amount. | FEAT-001, FEAT-002 / TASK-005, TASK-006 / P4, P5 | NI-V-004, NI-V-005 |
| IMG-006 | Administrator can compare all proposals with the original page and inspect omissions, including zero extracted entries. | FEAT-002 / TASK-006 / P5 | NI-V-005, NI-V-009 |
| DATA-006 | Every saved imported entry retains an authorized, resolvable reference to its original image. | FEAT-003 / TASK-007, TASK-008 / P6, P7 | NI-V-007, NI-V-011, NI-V-012 |
| UX-006 | A simple camera entry supports taking or choosing a photo without turning the main screen into administration. | FEAT-001 / TASK-004 / P3 | NI-V-001 |
| SYS-001 | Verify the import path on an Android phone; internet dependence is allowed. | All features / TASK-004, TASK-006, TASK-009 / P3, P5, P8 | NI-V-001, NI-V-015 |
| SYS-003 | Contributor, reviewer, administrator, and unauthorized requests receive only permitted record/image/decision access; check services and direct APIs, not UI hiding alone. | All features / TASK-004–TASK-009 / P3–P8 | NI-V-002, NI-V-013 |
| AG-006 | Shared no-invention safeguard: extraction or clarification must not fabricate missing customers, amounts, dates, or explanations. Voice-agent implementation is outside import scope. | FEAT-001, FEAT-002 / TASK-005, TASK-006 / P4, P5 | NI-V-004, NI-V-005 |
| CUS-004, CUS-006 | Distinct customers remain distinct; similar names must not silently merge or select a customer during import. Existing customer resolution is DEP-003. | FEAT-002, FEAT-003 / TASK-006, TASK-007 / P5, P6 | NI-V-005, NI-V-010 |
| FIN-003 | An old amount-owed-only record can become an opening balance without invented earlier purchases or payments. Candidate format is a TASK-002 decision. | FEAT-001, FEAT-003 / TASK-005, TASK-007 / P4, P6 | NI-V-003, NI-V-010 |
| DATA-001, DATA-002, DATA-003 | Imported entries retain customer, type, amount, and known details; balances derive from preserved history rather than model output. | FEAT-003 / TASK-007 / P6 | NI-V-007, NI-V-010 |
| DATA-004, DATA-005 | Import/reconciliation cannot overwrite or permanently delete saved financial history. A later correction uses the Ledger Service's existing correction capability, not destructive import edits. | FEAT-003 / TASK-007, TASK-008 / P6, P7 | NI-V-010, NI-V-012 |
| SAFE-002, SAFE-003, SAFE-004 | Store the authoritative proposal identity, exact details, and real confirming response; a provider assertion or UI acceptance flag alone cannot authorize a save. Confirming role/modality is a TASK-002 decision. | FEAT-002, FEAT-003 / TASK-006, TASK-007 / P5, P6 | NI-V-006, NI-V-007 |
| SAFE-005 | Rejection, uncertainty, or changed details cannot authorize the old proposal; require confirmation of the revised details. | FEAT-002, FEAT-003 / TASK-006, TASK-007 / P5, P6 | NI-V-006 |
| SAFE-006 | A confirmation is specific to its proposal; retries and concurrent confirmation cannot duplicate a financial entry. | FEAT-003 / TASK-007, TASK-008 / P6, P7 | NI-V-008, NI-V-011 |
| SAFE-007 | Retain the proposal, confirming response, saved-entry outcome, and image relationship for authorized inspection. | FEAT-003 / TASK-007, TASK-008 / P6, P7 | NI-V-007, NI-V-012 |
| SAFE-008 | Ledger Service rechecks customer identity and financial rules at mutation time; no adapter, model, or review client can bypass them. | FEAT-003 / TASK-007 / P6 | NI-V-006, NI-V-010 |

### Conditional requirements and design gates

The engineer has resolved prerequisite scope and confirmation as recorded in
[decisions.md](../../../ai_assistant/features/notebook-import/decisions.md).
Sample/provider matters remain acceptance gates; no safeguard is waived.

- **SAFE-001 versus IMG-004 — resolved:** The engineer approved explicit per-entry
  confirmation by an authorized import reviewer without spoken confirmation.
  Exact-current-entry authorization, replay prevention and financial checks still
  apply; spoken ledger-user operations keep SAFE-001. TASK-010/F1 and TASK-011/F2
  now supply the approved minimal access/customer/ledger foundation and must carry
  the corresponding SYS, CUS, FIN, DATA and SAFE tests before import integration.
- **CUS-001–CUS-003 and CUS-005:** customer registration and spoken-name resolution
  are external ledger/customer capabilities. If approved import scope creates new
  customers or uses spoken resolution, explicitly map these requirements to its
  design/tests through DEP-003; otherwise block unresolved customers for review.
- **FIN-001, FIN-002, FIN-004:** if the agreed candidate contract includes purchases
  or payments, extend NI-V-010 with balance addition, payment reduction, and
  overpayment rejection. Opening-balance support under FIN-003 is already required.
  Do not assume every notebook mark has one of these meanings before sample review.
- **SYS-002:** sign-in method is DEP-001; import tests consume real authorization
  and session behavior without inventing a separate authentication mechanism.
- **UX-001, UX-005 and architecture AD-05:** preserve the simple main voice screen
  while supporting a separate visual import-review experience under IMG-003/006.
  TASK-002 records that boundary; no new primary-screen reading/typing requirement.

## Planned verification scenarios

| ID | Observable scenario and required evidence | Main owner |
| --- | --- | --- |
| NI-V-001 | On Android, take and choose a photo, submit successfully, cancel, deny camera permission, and recover from a failed submission; inspect the unchanged main-screen purpose and actual review delivery. | TASK-004 |
| NI-V-002 | Allowed and disallowed roles exercise upload, image retrieval, review listing, correction, and confirmation through direct requests and the UI; denied actions disclose no protected image/record and mutate nothing. | TASK-004, TASK-006, TASK-007 |
| NI-V-003 | A legible representative page yields unreviewed candidates associated with the original image; assert zero financial writes before confirmation. Include an amount-owed-only record. | TASK-005 |
| NI-V-004 | Unreadable, partial, empty, malformed, and failed provider results produce visible uncertainty or failure rather than invented details or confirmed records; retain a reviewable original where intake succeeded. | TASK-005 |
| NI-V-005 | Compare photo and individual proposals; correct one while others remain unchanged; expose ambiguous customers and absent details; reject independently. | TASK-006 |
| NI-V-006 | Exercise omitted/empty confirmation, rejection, changed candidate details, stale UI, wrong proposal/image, reused response, and missing customer state; compare the complete authorization inputs with the final mutation checks and assert no unauthorized save. | TASK-006, TASK-007 |
| NI-V-007 | Correct and individually confirm one candidate from a multi-entry page; assert only that entry and correct balance/history are durably saved, with proposal/response/image evidence. This implements source acceptance example T-005. | TASK-007, TASK-009 |
| NI-V-008 | Repeat and concurrently submit confirmation, including one response aimed at another proposal; prove one durable result and no duplicate financial entry. | TASK-007, TASK-008 |
| NI-V-009 | Compare a full page containing a deliberately omitted entry against all proposals, also with zero proposals; demonstrate an administrator can identify the omission without claiming automatic detection. | TASK-006, TASK-009 |
| NI-V-010 | Resolve identical/similar customer names without merging, import an opening balance without invented history, and apply agreed type-specific ledger rules. Check ledger state before and after rejected financial changes. | TASK-007 |
| NI-V-011 | Interrupt image/database operations and lose a response after a successful ledger commit; retry safely, reconcile to durable state, and never report a new successful import without a real commit or a verified replay. | TASK-004, TASK-007, TASK-008 |
| NI-V-012 | Restart between review and confirmation and after commit; retrieve the source/confirmation/history with proper access. Retention or cleanup must not break required financial provenance. | TASK-008 |
| NI-V-013 | Revoke access during an open review, use another user's image/candidate identifiers, and inspect error/log paths; enforce authorization again on mutation and avoid exposing financial records or source photos. | TASK-006, TASK-008 |
| NI-V-014 | Using approved representative, synthetic/redacted samples, record extraction quality, actual latency, upload limits, and recovery behavior against TASK-002's agreed measurable criteria; never invent a threshold or claim quality from a mocked provider. | TASK-005, TASK-009 |
| NI-V-015 | Run contributor → extraction → review/correction/rejection → confirmed ledger → original-image inspection on the real approved Android/browser, backend, storage, authorization, provider, and ledger path. Record revision, environment, fixtures, outcomes, and limitations. | TASK-009 |

Unit and adapter-contract tests may use deterministic doubles to exercise failure
branches. Final acceptance needs real component integration and the main Android
path; a mocked ledger or only compiler/linter checks cannot establish E2E success.

## Nonfunctional acceptance planning

| Concern | Existing authority and planned evidence | Decision needed before verification |
| --- | --- | --- |
| Access and privacy | SYS-003; product principles §6; architecture §9. NI-V-002/013 inspect authorization and exposure through images, records, errors, and diagnostics. | DEP-001 roles/session contract and TASK-002 sample handling, access, retention, and diagnostic rules. |
| Durability and integrity | DATA-001–006, SAFE-003–008; AD-07/08. NI-V-008/011/012 check transactions, replay, restart recovery, and preserved provenance. | LLD transaction/retry boundaries and DEP-003 real ledger contract. |
| Usability and compatibility | UX-006, SYS-001; product §4. NI-V-001/005/009/015 check the camera and separate review view from the stakeholder perspective. | Supported Android/browser and review-device criteria in TASK-002; no dashboard expansion. |
| Provider quality and responsiveness | Requirements §13 defers measured targets until samples exist. NI-V-004/014 records uncertainty, extraction quality, latency, and recoverable provider failure. | DEP-002 sample set, supported fields, upload bounds, evaluation method, and human-approved measurable targets; no numeric target is fabricated here. |

## Authoritative state and risky snapshots

| State | Meaning and required review challenge | Planned evidence |
| --- | --- | --- |
| Stored source photo and import ownership | Original evidence and access ownership. Provider output cannot replace the image; client identifiers do not grant access. | NI-V-002/009/012/013 |
| Provider/extraction response | Untrusted and possibly partial, empty, malformed, outdated, or failed snapshot. It never authorizes a financial write. | NI-V-003/004 |
| Rendered review page | A snapshot of candidates and decisions; it may be stale after another correction, session interruption, or role change. Displayed acceptance cannot authorize mutation alone. | NI-V-005/006/013 |
| Stored reviewed details and confirmation evidence | Decision input must identify the exact current candidate/proposal, authorized actor, and confirming response used by the mutation. A changed detail invalidates old authorization. | NI-V-006/007/008 |
| Ledger commit and result | Financial source of truth. Success requires a real durable mutation or a verified replay of the same completed operation; network timeout is not proof of failure or success. | NI-V-007/008/010/011 |

## Bidirectional maintenance rule

1. Phase 2 adds requirement IDs to every relevant class/sequence element and
   identifies intended source locations as **planned**, without links claiming
   absent code exists. Each design element points back to its task and requirement.
2. Each implementation PR replaces planned locations with clickable repository
   links to actual class definitions, at the reviewed revision, and records the
   reverse design-element reference beside the implemented class/module.
3. Each test records its verified requirement IDs and `NI-V-*` scenario; this file
   gains exact test-definition links and evidence links in the same PR. Every
   requirement row must lead to tests, and every test must lead back to its row.
4. Tasks record commit hashes and PR URLs; commit footers and PR bodies identify
   their tasks and affected requirements. PR bodies state their parent and every
   additional dependency. The execution-plan graph remains authoritative.
5. Evidence records the checked revision, command or manual steps, environment,
   result, and gaps. P8 audits both directions, actual class links, architecture
   component coverage, and merged dependency status before claiming completion.

Current evidence: none for runtime behavior. Phase 1 can verify source alignment,
ID/dependency consistency, and document links only; tests, LLD, class definitions,
provider quality, and E2E execution remain future work behind human review gates.
