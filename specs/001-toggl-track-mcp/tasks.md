# Tasks: Toggl Track MCP Server

**Input**: Design documents from `/specs/001-toggl-track-mcp/`
**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [quickstart.md](./quickstart.md), [contracts/](./contracts/)

**Tests**: Included because the feature specification and implementation plan require independently testable user stories, schema coverage verification, mocked integration coverage, and quickstart validation.

**Organization**: Tasks are grouped by user story so each story can be implemented and tested as an independent increment after shared foundation work is complete.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel because it touches different files and has no dependency on another incomplete task in the same phase.
- **[Story]**: User story label for story phases only.
- Every task includes an exact file path or path group.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize package, test, documentation, and secret-handling scaffolding.

- [X] T001 Update project metadata, Python requirement, dependencies, optional dev dependencies, and package-data settings in `pyproject.toml`
- [X] T002 Create package entry files in `src/toggl_mcp/__init__.py`, `src/toggl_mcp/__main__.py`, and `src/toggl_mcp/py.typed`
- [X] T003 [P] Create test package structure and shared fixture placeholders in `tests/conftest.py`, `tests/unit/__init__.py`, `tests/contract/__init__.py`, and `tests/integration/__init__.py`
- [X] T004 [P] Create documentation skeleton files in `README.md`, `docs/capability-reference.md`, `docs/security.md`, `docs/troubleshooting.md`, and `docs/schema-updates.md`
- [X] T005 [P] Add safe placeholder environment documentation in `.env.example`
- [X] T006 [P] Verify secret and local environment ignores for `.env`, `.env.*`, and local test artifacts in `.gitignore`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Build the reusable configuration, authentication, schema, client, tool, server, and error foundations required by all user stories.

**Critical**: No user story work should begin until this phase is complete.

### Tests for Foundational Components

- [X] T007 [P] Add configuration validation tests for credential modes, base URL validation, and defaults in `tests/unit/test_config.py`
- [X] T008 [P] Add BasicAuth credential derivation and redaction tests in `tests/unit/test_auth.py`
- [X] T009 [P] Add safe error envelope serialization and redaction tests in `tests/unit/test_errors.py`
- [X] T010 [P] Add secret-redacting logging tests in `tests/unit/test_logging.py`
- [X] T011 [P] Add Swagger loading, required metadata, duplicate operation ID, and deprecated-operation tests in `tests/unit/test_swagger.py`
- [X] T012 [P] Add Toggl request preparation and response-normalization unit tests in `tests/unit/test_client.py`
- [X] T013 [P] Add MCP tool registry model and deterministic tool-name tests in `tests/unit/test_tools.py`

### Implementation for Foundational Components

- [X] T014 Implement `AppConfig` loading and validation in `src/toggl_mcp/config.py`
- [X] T015 Implement `TogglCredential` BasicAuth modes and redacted diagnostics in `src/toggl_mcp/auth.py`
- [X] T016 Implement `SafeError` categories and response helpers in `src/toggl_mcp/errors.py`
- [X] T017 Implement credential-redacting logging helpers in `src/toggl_mcp/logging.py`
- [X] T018 Implement bundled `swagger.json` loading and raw Swagger validation in `src/toggl_mcp/swagger.py`
- [X] T019 Implement base Toggl HTTP request and response types in `src/toggl_mcp/client.py`
- [X] T020 Implement MCP tool registry entities and operation lookup in `src/toggl_mcp/tools.py`
- [X] T021 Implement low-level MCP server construction shell in `src/toggl_mcp/server.py`

**Checkpoint**: Configuration, credentials, errors, logging, Swagger parsing, Toggl client shell, tool registry shell, and MCP server shell are unit-testable.

---

## Phase 3: User Story 1 - Launch and Connect to Toggl Track (Priority: P1)

**Goal**: A user can configure credentials, launch the server through `uvx`, connect from an MCP client, and run a read-only Toggl verification action.

**Independent Test**: Follow the documented first-run flow with mocked Toggl HTTP, list MCP tools, invoke the read-only identity verification tool, and confirm structured output or safe credential errors.

### Tests for User Story 1

- [X] T022 [P] [US1] Add CLI contract tests for `toggl-mcp --transport stdio`, missing credentials, invalid credentials, and safe stderr output in `tests/contract/test_cli_contract.py`
- [X] T023 [P] [US1] Add MCP stdio startup and read-only verification integration tests in `tests/integration/test_mcp_server_stdio.py`

### Implementation for User Story 1

- [X] T024 [US1] Configure `toggl-mcp` console script and bundled `swagger.json` package data in `pyproject.toml`
- [X] T025 [US1] Implement CLI transport selection, environment loading, and startup error handling in `src/toggl_mcp/cli.py`
- [X] T026 [US1] Wire module execution to the CLI entry point in `src/toggl_mcp/__main__.py`
- [X] T027 [US1] Implement server startup lifecycle that validates config, loads Swagger, and registers the verification capability in `src/toggl_mcp/server.py`
- [X] T028 [US1] Implement read-only `GET /me` verification tool selection and argument handling in `src/toggl_mcp/tools.py`
- [X] T029 [US1] Implement authenticated `GET /me` request execution and safe failure mapping in `src/toggl_mcp/client.py`
- [X] T030 [US1] Document minimal first-run `uv run`, `uvx`, credential, and MCP client setup in `README.md`

**Checkpoint**: User Story 1 is independently functional as the MVP.

---

## Phase 4: User Story 2 - Use Toggl Track Capabilities Through MCP (Priority: P2)

**Goal**: MCP clients can discover and invoke schema-backed Toggl Track capabilities for all supported non-deprecated operations in `swagger.json`.

**Independent Test**: Compare `list_tools` output against `swagger.json`, then complete mocked representative read, create, update, delete, report, and error workflows.

### Tests for User Story 2

- [X] T031 [P] [US2] Add MCP tool coverage contract tests for 279 target non-deprecated operations in `tests/contract/test_mcp_tool_contract.py`
- [X] T032 [P] [US2] Add Toggl HTTP boundary contract tests for path, query, JSON body, form-data, file, auth, and content-type mapping in `tests/contract/test_toggl_http_contract.py`
- [X] T033 [P] [US2] Extend Swagger unit tests for parameter conversion, `$ref` resolution, response media types, and side-effect classification in `tests/unit/test_swagger.py`
- [X] T034 [P] [US2] Extend tool unit tests for input schema generation, output schema generation, descriptions, unsupported rationale, and deprecated exclusion in `tests/unit/test_tools.py`
- [X] T035 [P] [US2] Add representative mocked workflow integration tests for identity, workspaces, projects, time entries, reports, and error cases in `tests/integration/test_representative_workflows.py`

### Implementation for User Story 2

- [X] T036 [US2] Implement full Swagger operation normalization for paths, methods, parameters, bodies, media types, tags, deprecated flags, and side effects in `src/toggl_mcp/swagger.py`
- [X] T037 [US2] Implement MCP tool name, description, input schema, output schema, and annotation generation for every supported operation in `src/toggl_mcp/tools.py`
- [X] T038 [US2] Implement generic MCP `list_tools` and `call_tool` handlers backed by the operation registry in `src/toggl_mcp/server.py`
- [X] T039 [US2] Implement path, query, JSON body, form-data, and file request serialization in `src/toggl_mcp/client.py`
- [X] T040 [US2] Implement JSON, plain text, iCalendar, PDF, and unexpected content response normalization in `src/toggl_mcp/client.py`
- [X] T041 [US2] Implement HTTP status, transport, rate-limit, and schema-mismatch error mapping in `src/toggl_mcp/errors.py` and `src/toggl_mcp/client.py`
- [X] T042 [US2] Implement coverage data for supported, deprecated, unsupported, and undocumented operations in `src/toggl_mcp/tools.py`

**Checkpoint**: User Story 2 is independently testable through schema coverage and representative mocked workflows.

---

## Phase 5: User Story 3 - Rely on Complete Documentation (Priority: P3)

**Goal**: Users and maintainers can install, configure, operate, troubleshoot, verify, and update the MCP server using complete documentation without reading source code.

**Independent Test**: A reviewer unfamiliar with the repository can use only the documentation to configure the server, run verification, execute one common workflow, find security/troubleshooting guidance, and understand schema-update verification.

### Tests for User Story 3

- [X] T043 [P] [US3] Add documentation command contract tests for coverage and capability generation in `tests/contract/test_docs_contract.py`
- [X] T044 [P] [US3] Add documentation generation and safe-placeholder unit tests in `tests/unit/test_docs.py`

### Implementation for User Story 3

- [X] T045 [US3] Implement documentation coverage and capability-reference generation services in `src/toggl_mcp/docs.py`
- [X] T046 [US3] Add `toggl-mcp-docs coverage` and `toggl-mcp-docs generate-capabilities` CLI handlers in `src/toggl_mcp/cli.py`
- [X] T047 [US3] Configure `toggl-mcp-docs` console script in `pyproject.toml`
- [X] T048 [US3] Generate the schema-backed capability reference in `docs/capability-reference.md`
- [X] T049 [US3] Expand user and maintainer documentation for purpose, install, `uvx`, MCP client config, credentials, testing, releases, and schema updates in `README.md`
- [X] T050 [P] [US3] Write credential handling, redaction, and destructive-action safety guidance in `docs/security.md`
- [X] T051 [P] [US3] Write troubleshooting guidance for missing credentials, auth failures, permission errors, rate limits, schema drift, and MCP client launch failures in `docs/troubleshooting.md`
- [X] T052 [P] [US3] Write schema update, coverage verification, and release process guidance in `docs/schema-updates.md`
- [X] T053 [P] [US3] Add safe MCP client and local `uvx --from` examples in `docs/examples/mcp-client-config.json` and `docs/examples/local-uvx.md`

**Checkpoint**: User Story 3 is independently testable through docs command tests and a documentation-only reviewer walkthrough.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Validate quality, packaging, security, and operational readiness across all user stories.

- [X] T054 [P] Add live integration test marker and default skip behavior in `pyproject.toml` and `tests/conftest.py`
- [X] T055 [P] Add startup and `list_tools` performance regression tests in `tests/integration/test_mcp_server_stdio.py`
- [X] T056 [P] Add package console-script smoke tests for installed-command behavior in `tests/contract/test_cli_contract.py`
- [X] T057 Review documentation for real-looking secrets, private IDs, and unsafe examples in `README.md`, `docs/security.md`, `docs/troubleshooting.md`, `docs/schema-updates.md`, `docs/capability-reference.md`, and `docs/examples/mcp-client-config.json`
- [X] T058 Run linting and fix reported issues in `src/toggl_mcp/`, `tests/unit/`, `tests/contract/`, and `tests/integration/`
- [X] T059 Run full test and quickstart validation, then update drifted commands in `specs/001-toggl-track-mcp/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 Setup**: No dependencies.
- **Phase 2 Foundational**: Depends on Phase 1; blocks all user stories.
- **Phase 3 User Story 1**: Depends on Phase 2; MVP scope.
- **Phase 4 User Story 2**: Depends on Phase 2 and can be developed independently, but full end-to-end value improves after User Story 1 launch wiring.
- **Phase 5 User Story 3**: Depends on Phase 2 and can start once the tool registry contract is stable; final docs depend on User Stories 1 and 2 behavior.
- **Phase 6 Polish**: Depends on the desired user stories being complete.

### User Story Dependencies

- **US1 (P1)**: Required for MVP launch and verification; no dependency on US2 or US3.
- **US2 (P2)**: Requires foundational Swagger/client/server pieces; does not require US3.
- **US3 (P3)**: Requires stable CLI and capability registry behavior from US1/US2 to finalize generated docs.

### Within Each User Story

- Add story-specific tests before implementation tasks.
- Implement models and registry logic before server dispatch.
- Implement client request mapping before workflow integration tests can pass.
- Update documentation after commands and behavior are stable.

## Parallel Opportunities

- Setup tasks T003-T006 can run in parallel after T001 is understood.
- Foundational tests T007-T013 can run in parallel.
- Foundational implementation tasks T014-T021 are mostly sequential where modules depend on earlier abstractions, but T016 and T017 can proceed independently after T014.
- US1 tests T022-T023 can run in parallel.
- US2 tests T031-T035 can run in parallel.
- US3 tests T043-T044 and documentation pages T050-T053 can run in parallel.
- After Phase 2, US1 and parts of US2 can proceed in parallel if changes to `server.py`, `tools.py`, and `client.py` are coordinated.

## Parallel Example: User Story 1

```text
Task: "T022 [US1] Add CLI contract tests in tests/contract/test_cli_contract.py"
Task: "T023 [US1] Add MCP stdio startup tests in tests/integration/test_mcp_server_stdio.py"
```

## Parallel Example: User Story 2

```text
Task: "T031 [US2] Add MCP tool coverage contract tests in tests/contract/test_mcp_tool_contract.py"
Task: "T032 [US2] Add Toggl HTTP boundary contract tests in tests/contract/test_toggl_http_contract.py"
Task: "T035 [US2] Add representative workflow integration tests in tests/integration/test_representative_workflows.py"
```

## Parallel Example: User Story 3

```text
Task: "T050 [US3] Write security guidance in docs/security.md"
Task: "T051 [US3] Write troubleshooting guidance in docs/troubleshooting.md"
Task: "T052 [US3] Write schema update guidance in docs/schema-updates.md"
Task: "T053 [US3] Add safe MCP client examples in docs/examples/mcp-client-config.json"
```

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 Setup.
2. Complete Phase 2 Foundational.
3. Complete Phase 3 User Story 1.
4. Validate `uv run toggl-mcp --transport stdio`, `uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio`, MCP tool listing, and read-only `GET /me` verification with mocked Toggl HTTP.

### Incremental Delivery

1. Deliver US1 for install, launch, credential validation, and read-only verification.
2. Deliver US2 for full schema-backed Toggl operation discovery and invocation.
3. Deliver US3 for generated capability reference and production-ready user/maintainer docs.
4. Finish Phase 6 quality, security, packaging, and quickstart validation.

### Validation Gates

- All tasks must preserve `swagger.json` as the authoritative API reference.
- Non-deprecated operation coverage must remain at 100% exposed or explicitly unsupported.
- Credential values must not appear in tests, logs, generated docs, or errors.
- Network-dependent tests must stay mocked by default unless marked live and explicitly enabled.
