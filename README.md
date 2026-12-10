<h1 align="center">Sajelly</h1>

<p align="center"><strong>Technical entry point for contributors</strong></p>

Welcome to Sajelly ❤️

This README helps engineers understand the repository, find the authoritative
documents for their work, and begin contributing without duplicating knowledge.

Sajelly (Arabic: **سجلى**, meaning “record for me”) is a people-first product.
Its purpose, users, experience, capabilities, and product boundaries are owned
by the [product definition](docs/product_definition.md).

## Project status

**Sajelly has a minimal runnable backend with a health endpoint and GitHub
quality gates. Product features remain in planning and system design.**

The repository also contains the product definition, system requirements,
architecture drafts, delivery epics, engineering workflow, and an early UI
reference. The backend currently reports process liveness only; customer,
financial, authentication, and AI features are not implemented.

## Run the backend

The backend is a Python 3.11 application built on FastAPI and served by
Uvicorn. The [architecture](docs/architecture/README.md#external-dependencies)
lists its dependencies and what each one is for.

For container-based development with VS Code or the host terminal, follow the
[Docker development guide](backend/.devcontainer/README.md).

### 1. Install

From `Sajelly/backend`:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install --upgrade pip setuptools wheel
.venv/bin/python -m pip install -r requirements-dev.txt
```

The [development installation](backend/requirements-dev.txt) uses setuptools'
strict editable mode: existing source files are linked into the installed
package. Reinstall after adding, removing or renaming files, changing packaging
configuration, or replacing a linked file. CI uses a regular installation.

### 2. Run the tests

```bash
.venv/bin/python -I -m pytest
```

`-I` runs Python isolated: the backend folder stays off the import path, so the
tests exercise the installed package rather than importing the checkout directly.

### 3. Start the server

```bash
.venv/bin/python -I -m uvicorn src.app:app --host 127.0.0.1 --port 8000
```

### 4. Check that it is up

In a second terminal:

```bash
curl http://127.0.0.1:8000/api/health
```

The server answers `{"status":"ok"}`. That confirms the process is running,
not that a database or product feature is ready.

## Documentation map

Each document owns a different kind of knowledge. Follow its links when broader
context is needed; do not copy that context into another document.

| Document | Owns | Primary readers |
| --- | --- | --- |
| [Sales domain](docs/domain/sales.md) | The terms used by people who record sales. | Everyone. |
| [Product definition](docs/product_definition.md) | Product purpose, users, value, intended experience, capabilities, principles, and scope. | Everyone; especially product, intent, and analysis contributors. |
| [System requirements](docs/requirements/system_requirements.md) | Testable system behavior, constraints, requirement IDs, and acceptance examples. | Analysts, designers, implementers, and testers. |
| [Backend architecture](docs/architecture/README.md) | System boundaries, components, responsibilities, interactions, and technical trade-offs. | Architects, designers, implementers, testers, and deployment engineers. |
| [Architecture diagrams](docs/architecture/README.md#3-the-system-in-four-views-c4) | Visual system context, containers, and backend components. | Technical contributors who need a structural overview. |
| [Backend low-level design](backend/docs/design/README.md) | How the backend is built inside the architecture: structure, contracts and their diagrams. | Designers, implementers, and testers. |
| [Feature workspaces](ai_assistant/features) | Epic boundaries, working artifacts, and feature-specific exploration. | Epic owners and contributing specialists. |
| [Engineering guides](ai_assistant/guides/README.md) | How human and agent engineers collaborate and where their artifacts belong. | All human and agent contributors. |
| [Backend conventions](backend/docs/design/README.md#implementation-conventions) | Project rules for persistence models and HTTP routes. | Implementers and reviewers. |
| [Backend source](backend/src/) and [tests](backend/test/) | The implementation and its verification. | Implementers and testers. |
| [Zorba entry point](ZORBA.md) | Where the AI assistant workspace connects to Sajelly. | Contributors using or improving the engineering workflow. |

The links describe a dependency of knowledge, not a mandatory work sequence:

~~~text
Product definition
        ↓ informs
System requirements
        ↓ constrain
Architecture
        ↓ guides
Design, implementation, testing, and deployment
~~~

A specialist should read as far upstream or downstream as the task requires.
For example, an Implementer may begin with a feature and architecture decision,
then follow a requirement link to understand expected behavior and a product
definition link to understand the user outcome. The Implementer should not copy
those documents into an implementation note.

## Recommended reading paths

### New contributor

1. Read the [product definition](docs/product_definition.md).
2. Read the [system requirements](docs/requirements/system_requirements.md).
3. Review the [backend architecture](docs/architecture/README.md) and
   its [diagrams](docs/architecture/README.md#3-the-system-in-four-views-c4).
4. Choose the relevant [delivery epic](product-backlog/epics).
5. Read the [engineering workspace guide](ai_assistant/guides/README.md) before
   creating feature artifacts or invoking a Zorba specialist.

### Product or requirements work

Start with the product definition and system requirements. Preserve product
intent in the product definition; put observable, testable behavior in the
requirements. Link the two instead of maintaining parallel descriptions.

### Architecture or design work

Start with the requirement IDs in scope, then read the product definition when
the user outcome or product boundary affects a decision. Record system-level
decisions in architecture documents and detailed component decisions in the
relevant feature workspace.

### Implementation or testing work

Begin with the assigned feature, applicable requirement IDs, and accepted
architecture or design. Follow source links when context is missing. Code and
tests are the implementation evidence; do not create Markdown copies of them.

### Deployment work

Read the runtime architecture, operational requirements, and the features being
released. Keep environment, delivery, observability, and recovery decisions in
their owning deployment artifacts.

## Delivery epics

| Epic | Responsibility |
| --- | --- |
| EP-01: Web App & User Experience (not yet documented) | Accessible client experience and user interaction. |
| EP-02: Speech Processing (not yet documented) | Speech-to-text and text-to-speech integration. |
| EP-03: Conversation & Agent (not yet documented) | Intent, conversation context, and ledger-tool coordination. |
| EP-04: Customers, Ledger & Safety (not yet documented) | Customer records, financial history, validation, and confirmation safeguards. |
| [EP-05: Notebook Image Import](product-backlog/epics/EPIC-001-notebook-import/README.md) | Image extraction and review-before-save workflow. |
| EP-06: Deployment, Access & Diagnostics (not yet documented) | Hosting, access, persistence, observability, and operational safety. |

The first runnable slice and its acceptance criteria are defined in the
[system requirements](docs/requirements/system_requirements.md).
Epics describe ownership and delivery boundaries; they do not redefine the
product or system requirements.

## Repository layout

~~~text
Sajelly/
├── README.md                 # Technical contributor entry point
├── ai_assistant/
│   ├── guides/               # Reusable engineering guidance
│   ├── roles/                # Engineering responsibilities and contracts
│   └── features/             # Activity working artifacts
├── product-backlog/epics/     # Documented delivery epics
├── backend/                  # Backend application, integration tests, and design contracts
├── frontend/
│   └── docs/                 # Early UI reference
└── docs/
    ├── product_definition.md
    └── system_requirements.md
~~~

Sajelly is a self-contained application inside the Web Academy repository.
Its engineering guidance, source code, and dependencies belong within Sajelly.
Use the [WebAcademy guidance](../AGENTS.md) as a reference. Sajelly’s own guidance is authoritative for this project.
Verify changes against its own product definition, requirements, and architecture.

## Contribution expectations

- Keep each change small, reviewable, and connected to a product outcome or
  requirement.
- Update knowledge in the document that owns it; link from related documents.
- Agree on inputs, outputs, and failure behavior where components meet.
- Add focused tests with implementation and independently verify meaningful
  user behavior.
- Report what was actually verified, including limitations and unknowns.
- Challenge assumptions that make the product confusing, unsafe, inaccessible,
  or difficult to operate.
- Use synthetic data in shared development materials. Never commit customer
  records, recordings, credentials, or other private information.

See the [engineering guides](ai_assistant/guides/README.md) for collaboration
and review guidance, and the [Zorba role](ai_assistant/roles/zorba.md)
for clarifying the goal and planning the work.
