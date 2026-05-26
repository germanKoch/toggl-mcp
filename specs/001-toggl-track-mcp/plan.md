# Implementation Plan: Toggl Track MCP Server

**Branch**: `001-toggl-track-mcp` | **Date**: 2026-05-26 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-toggl-track-mcp/spec.md`

## Summary

Implement a Python 3.12 MCP server for Toggl Track that can be launched through `uvx`, reads the bundled `swagger.json` as the authoritative Toggl API description, exposes one discoverable MCP tool for each non-deprecated Toggl operation, and ships production-ready user and maintainer documentation. The implementation will use the official MCP Python SDK low-level server APIs for direct schema-backed tool listing and dispatch, `httpx` for Toggl HTTP calls, and a schema parser that converts Swagger 2.0 operations into MCP tool contracts at startup.

## Technical Context

**Language/Version**: Python 3.12+  
**Primary Dependencies**: Official MCP Python SDK (`mcp`), `httpx`, `pydantic`, `jsonschema`, `typer` for local documentation/coverage utilities, `pytest`, `pytest-httpx`, `ruff`  
**Storage**: N/A for runtime persistence; packaged `swagger.json` is read-only reference data  
**Testing**: `pytest` with mocked Toggl HTTP calls, schema conversion tests, MCP tool-list/call contract tests, documentation command smoke tests, and opt-in live integration tests  
**Target Platform**: Local/user-controlled MCP execution on macOS, Linux, and Windows where Python 3.12+ and `uvx` are available  
**Project Type**: Python package exposing a console-script MCP server and maintainer utilities  
**Performance Goals**: Server startup and MCP tool listing complete in under 2 seconds on a typical developer machine; individual Toggl calls add under 100 ms local overhead beyond Toggl network latency  
**Constraints**: Must run from `uvx`; must not store credentials; must not log credential values; must keep 279 non-deprecated Swagger operations discoverable or explicitly excluded with rationale; must preserve API pagination/filter/date/workspace controls  
**Scale/Scope**: 206 Swagger paths, 280 operations, 279 non-deprecated operations, 47 tags, 230 schema definitions, with representative workflow tests across identity, workspaces, projects, time entries, reports, and errors

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The current constitution file is still the generated placeholder template and contains no ratified project-specific gates. Enforceable gates for this plan are therefore derived from `AGENTS.md` and the feature specification:

- Source code stays under `src/toggl_mcp/` and tests under `tests/`.
- API-facing Toggl client behavior remains separated from MCP server/tool wiring.
- Public functions use type hints and idiomatic Python naming.
- Network-dependent tests are mocked by default and opt-in when live.
- Secrets are supplied through environment/MCP client configuration and never committed.
- Documentation must cover `uvx` launch, MCP client configuration, credential handling, troubleshooting, testing, releases, and schema updates.

**Gate Status**: PASS. No constitution violations.

## Project Structure

### Documentation (this feature)

```text
specs/001-toggl-track-mcp/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── cli.md
│   ├── mcp-tools.md
│   └── toggl-http.md
└── tasks.md
```

### Source Code (repository root)

```text
src/toggl_mcp/
├── __init__.py
├── __main__.py              # console-script entry point for uvx
├── cli.py                   # command parsing and transport selection
├── config.py                # environment/MCP configuration parsing
├── errors.py                # safe structured error model
├── logging.py               # secret-redacting logging helpers
├── server.py                # MCP low-level server assembly
├── swagger.py               # Swagger loading, validation, and normalization
├── tools.py                 # MCP tool registry and dispatcher
├── client.py                # Toggl HTTP client
├── auth.py                  # BasicAuth credential handling
├── docs.py                  # capability/documentation generation helpers
└── py.typed

tests/
├── contract/
│   ├── test_cli_contract.py
│   ├── test_mcp_tool_contract.py
│   └── test_toggl_http_contract.py
├── integration/
│   ├── test_mcp_server_stdio.py
│   └── test_representative_workflows.py
├── unit/
│   ├── test_auth.py
│   ├── test_client.py
│   ├── test_config.py
│   ├── test_errors.py
│   ├── test_swagger.py
│   └── test_tools.py
└── conftest.py

docs/
├── README.md or root README.md
├── capability-reference.md
├── troubleshooting.md
├── security.md
├── schema-updates.md
└── examples/
```

**Structure Decision**: Single Python package with a `src/` layout, matching repository guidelines. MCP wiring, Swagger normalization, Toggl HTTP behavior, credential handling, and documentation generation are separate modules so each can be tested independently.

## Complexity Tracking

No constitution violations require justification.

## Phase 0 Research Output

See [research.md](./research.md).

## Phase 1 Design Output

See [data-model.md](./data-model.md), [quickstart.md](./quickstart.md), and the contracts in [contracts/](./contracts/).

## Post-Design Constitution Check

The Phase 1 design keeps the same source/test layout, keeps network tests mocked by default, isolates credentials from source-controlled data, and adds verification artifacts for schema/documentation alignment.  

**Gate Status**: PASS. No unresolved clarifications and no constitution violations.
