<h1 align="center">Sajelly</h1>

Welcome to Sajelly ❤️

Sajelly (سجلى) means “record for me” in Arabic. We’re building it to help small
business owners track purchases, payments, and what customers owe by voice.

## Get started

Sajelly runs in [Docker](https://docs.docker.com/get-docker/), so you don't
install Python or its packages on your machine. You need Docker with
[Docker Compose](https://docs.docker.com/compose/install/) and a Bash terminal.
On Windows, use [Git Bash](https://gitforwindows.org/) or
[WSL](https://learn.microsoft.com/en-us/windows/wsl/install).
Open your terminal in `Sajelly/`. If you use `sudo` for Docker, put `sudo`
before each command.

**Set up the dev container** and wait for `Sajelly is ready`.

```sh
./sajelly-cli setup
```

**Run the tests** and look for `passed` in the summary.

```sh
./sajelly-cli test
```

After a pull, just run `./sajelly-cli test` again. It installs your current code
and any missing dependencies in the running container before testing.

Use `back` to target the backend, for example `./sajelly-cli test back`.
The frontend has no application or tests yet.

**Check the backend in your browser.** Start the server with live reload.

```sh
./sajelly-cli run back
```

Wait for `Application startup complete`, then open
[http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health).
You should see `{"status":"ok"}`. Press **Ctrl+C** in the terminal to stop the server.

| Command | What it does |
| --- | --- |
| `./sajelly-cli debug back` | Starts the backend server for [VS Code debugging](.devcontainer/README.md#-debug). |
| `./sajelly-cli down` | Removes the dev container and its image. |

🤖 **AI agents:** use these commands too, and never install Python or project
dependencies on the host.

## Project status

**Sajelly has a minimal runnable backend with a health endpoint and GitHub
quality gates. Product features remain in planning and system design.**

The repository also contains the product definition, system requirements,
architecture drafts, delivery epics, engineering workflow, and an early UI
reference. The backend currently reports process liveness only; customer,
financial, authentication, and AI features are not implemented.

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
4. Choose the relevant [delivery epic](planning/epics).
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
| [EP-05: Notebook Image Import](planning/epics/EPIC-001-notebook-import/README.md) | Image extraction and review-before-save workflow. |
| EP-06: Deployment, Access & Diagnostics (not yet documented) | Hosting, access, persistence, observability, and operational safety. |

The first runnable slice and its acceptance criteria are defined in the
[system requirements](docs/requirements/system_requirements.md).
Epics describe ownership and delivery boundaries; they do not redefine the
product or system requirements.

## Repository layout

~~~text
Sajelly/
├── README.md                 # Technical contributor entry point
├── sajelly-cli                # Set up, test, run and debug Sajelly in Docker
├── .devcontainer/            # The dev container behind sajelly-cli, and its guide
├── ai_assistant/
│   ├── guides/               # Reusable engineering guidance
│   ├── roles/                # Engineering responsibilities and contracts
│   └── features/             # Activity working artifacts
├── planning/                   # Delivery epics and tasks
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
and review guidance, and the [engineering activity contract](ai_assistant/roles/engineering_activity.md)
for clarifying the goal and planning the work.
