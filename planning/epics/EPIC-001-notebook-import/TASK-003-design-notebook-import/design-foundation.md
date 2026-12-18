# Notebook Import — runtime, access and ledger foundation

Purpose: establish authenticated responsibilities and durable ledger primitives
without introducing an unconfirmed financial writer or a voice application.
This is a design contract; runtime implementation still requires design approval.

Requirements: `SYS-002`, `SYS-003`, `CUS-004`, `CUS-006`, `DATA-001`–`DATA-005`,
`FIN-003`, `FIN-004`; preserve the existing first-release scope.
Architecture: [system boundary](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#2-system-boundary),
[API/Ledger Service/Store responsibilities](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#4-components-and-responsibilities),
[AD-07–AD-09](https://github.com/HUMANIAM/Sajelly/blob/4ee56187441641e5c874cf0c4c40bdabb74bd0f1/backend/docs/architecture/README.md#7-agreed-architecture-decisions).
Typed declarations: [foundation.py](notebook_import_design/foundation.py).
These declarations define types and interfaces, not implemented persistence or authorization.

## Deployment and scope

An independent `sajelly` Python package runs one FastAPI backend. SQLite runs
in a separate database container with persistent storage, preserving the existing
architecture. A private mounted image volume retains original photos across
backend restart; it is never mounted as public static content. The Android web
client talks only to the backend. The backend's Image Adapter alone calls the
configured external image provider. No other runtime dependency,
microservice, queue framework, or voice flow is introduced.

The minimal foundation supplies provisioned users/roles, sessions, customer
records, and append-only ledger history needed for imports. It does not implement
public sign-up, general customer management, purchases/payments by voice,
reporting, or deletion/correction of committed financial entries. Corrections of
saved imports require a later history-preserving ledger operation, never edits
to an imported candidate or deletion of its original ledger entry.

## Responsibility and runtime targets

Runtime target paths are relative to `Sajelly/backend/src/sajelly/`; they describe
implementation locations, not existing runtime definitions. Repositories contain
SQL, services own decisions/transactions, and routes only parse HTTP, authenticate
and map outcomes. Small methods delegate work to its owning layer.

| Classes | Runtime target | Responsibility |
| --- | --- | --- |
| `Settings` | `platform/config.py` | Required DB, cookie, image, provider and upload policies |
| `User`, `UserRoleGrant`, `AuthSession` | `auth/model.py` | Identity, multiple responsibility grants and durable sessions |
| `Actor`, `LoginRequest`, `SessionView` | `auth/schema.py` | Current actor, login inputs and safe session output |
| `AuthRepository`, `AuthService` | `auth/repo.py`, `auth/service.py` | Identity/session queries and lifecycle |
| `Customer`, core `LedgerEntry` | `ledger/model.py` | Distinct known customers and append-only history |
| `LedgerRepository`, foundation `LedgerService` operations | `ledger/repo.py`, `ledger/service.py` | History/balance queries and locking primitives; confirmation belongs to the later import slice |

`app.py` composes routes/dependencies; `platform/db.py` supplies request-scoped
sessions; `platform/errors.py` owns safe domain errors; `auth/provision.py` owns
operator provisioning. `platform/schema.py` supplies shared transport contracts.

## Identity and access

Use operator-provisioned username/password accounts. Hash passwords with Argon2
through `pwdlib`, following the [FastAPI password-hashing guidance](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/).
Use durable opaque server sessions, not the tutorial's JWT transport: a random
cookie secret maps by its stored hash to an expiring/revocable `AuthSession`.
No default password, pre-authenticated actor, trusted role header, or auth bypass.
Each request reloads enabled-user status and role grants; expired, revoked, or
disabled sessions fail before reading images or processing confirmation/replay.

Cookies are HttpOnly, SameSite=Lax, and Secure outside explicit local development.
Same-origin mutation checks and a per-session CSRF token protect cookie-authenticated
writes, including logout; login validates the configured trusted origin. Deployment
must use HTTPS, a configured origin, and bounded login attempts. Authentication
failure messages do not reveal account existence; logs exclude passwords, session
secrets, raw provider payloads, image bodies, and private financial details.

| Responsibility | Permitted operations |
| --- | --- |
| Image contributor | Submit, retry own submission, inspect own submission status/source |
| Import reviewer | Inspect review queue/source/candidates; extract, correct, reject, confirm |
| Administrator | Inspect all sources/proposals/history and omissions; provision accounts/customers through operator tools |

One person can hold several explicit grants. Administrator is not an implicit
reviewer: financial confirmation requires the reviewer grant. This minimal
deployment contains one business ledger; it makes no multi-tenant isolation claim.

## Later customer and ledger allocation

The foundation declaration module owns access, configuration and shared transport.
The following customer/ledger allocation describes later implementation primitives;
the separate confirmation contract introduces their full typed declarations.

`Customer`: UUID and identifying/display details, separate even for equal names.
Operators provision known customers; reviewers resolve to explicit existing IDs.
No name-only auto-create, merge, or first-match selection is permitted.

`LedgerEntry` retains customer/type/exact amount, known date/details and commit
time. Balance comes from recorded history. Financial history has no update/delete
endpoint. Real imported source/decision provenance arrives with the candidate-bound
confirmation slice, not with an invented source or decision in the foundation.

F2 delivers independently testable customer/history and ledger-locking primitives.
It does not claim complete `DEP-003` acceptance: candidate-bound decisions,
financial confirmation and replay are integrated and verified in P6 after P3–P5.
Its initial schema contains core `Customer`/`LedgerEntry` fields and explicit
entry origin; import-specific photo/candidate/decision foreign keys wait for the
real tables introduced by P3 onward. F2 tests seed clearly synthetic non-import
history in their isolated database only; F2 exposes no production financial writer,
unconfirmed mutation, fake decision/source placeholder, or dummy provenance ID.
P6 adds real provenance foreign keys, candidate/decision uniqueness, and a DB check
requiring all source/decision references for every notebook-import entry. Only
genuine non-import history can lack import references; null cannot stand in for
required imported provenance. Origin is server-controlled and cannot be patched.
Versioned migrations preserve existing history and validate constraints; they
never invent source evidence or relabel old rows as imports. Unexpected data
blocks migration pending explicit resolution. Do not rely on `create_all` to
silently skip schema changes. The class diagram depicts this final planned schema,
not a claim that F2 already contains candidate-bound foreign keys or confirmation.

## Auth and shared transport contracts

All routes are under `/api`. JSON DTOs forbid extra fields; required nullable
fields must be present, and explicit null means unknown/unresolved. Omission is
invalid except documented query defaults. Validate UUIDs, timestamps, enum values
and versions; send exact decimal amounts as strings rather than binary floats.
Secrets, private images, raw rejected values, and provider/database internals
never appear in the error envelope. An out-of-scope resource appears unavailable.

| DTO / runtime target module | Field contract |
| --- | --- |
| `LoginRequest` / `auth/schema.py` | Required username and password strings; password is input-only and never echoed/logged |
| `SessionView` / `auth/schema.py` | User ID, username, explicit responsibilities, session expiry, per-session CSRF token; no password/hash/session-cookie secret |
| `PageQuery` / `platform/schema.py` | Optional limit (default 20, range 1–100) and opaque cursor (default null); empty cursor invalid; unknown query parameters rejected |
| `ErrorEnvelope` / `platform/schema.py` | Error code, safe message, nullable field name, retryable boolean; no rejected raw values, DB/provider details, credentials or images |

| Method and route | Input / outcome | Authorization |
| --- | --- | --- |
| `POST /auth/login`, `GET /auth/session`, `POST /auth/logout` | Login/session state/revocation; cookie and CSRF controls above | Provisioned enabled account |

Successful login/session reads return `SessionView` with 200; logout returns 204
with no body. Authentication uses 401, forbidden action 403, out-of-scope/missing
resource 404, validation 422, and stale mutation 409. There is no public sign-up.
`AuthService` commits session/provisioning operations. Authenticate in a separate
read session so dependency reads do not start a mutation transaction; repositories
never commit implicitly.

## Subsequent design slices

The intake/extraction and entry-confirmation contracts are reviewed separately.
Until those slices are present, consult the preserved
[full-design snapshot](https://github.com/HUMANIAM/Sajelly/blob/3458539/ai_assistant/features/notebook-import/design.md) for their context, not a
claim that their runtime or declaration files already exist. The full design
contains no executed Android, database, concurrency or application evidence.
