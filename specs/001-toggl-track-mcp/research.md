# Research: Toggl Track MCP Server

## Decision: Use the official MCP Python SDK low-level server

**Rationale**: The official SDK is the primary Python implementation for MCP servers and clients. It supports standard MCP transports and low-level server control, which is a better fit for a large schema-backed API gateway than hand-writing hundreds of decorated functions. The low-level server can list tools from the parsed Swagger registry and dispatch calls through one tested pipeline while still presenting individual tools to MCP clients.

**Alternatives considered**:

- FastMCP decorators: simpler for small static servers, but awkward for 279 generated operations and direct Swagger input schemas.
- Third-party FastMCP package: attractive tooling, but the official SDK reduces dependency and compatibility risk.
- Custom JSON-RPC server: maximum control, but unnecessary protocol maintenance burden.

**References**:

- Official MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- MCP Python SDK installation docs: https://py.sdk.modelcontextprotocol.io/installation/

## Decision: Build MCP tools from `swagger.json` at startup

**Rationale**: Runtime schema loading keeps `swagger.json` as the single source of truth and avoids generated code drift. Startup will parse and normalize Swagger 2.0 paths, methods, parameters, request bodies, response metadata, tags, and deprecation flags into an operation registry. MCP `list_tools` returns one tool per supported non-deprecated operation. MCP `call_tool` validates arguments and dispatches the matching Toggl HTTP request.

**Alternatives considered**:

- Generate Python wrapper files from Swagger: faster runtime listing, but creates large generated code churn and harder reviews.
- Manually implement common Toggl tools only: easier initial delivery, but fails full coverage requirements.
- Single generic `toggl_request` tool: easy to maintain, but fails discoverability and per-operation documentation requirements.

## Decision: Default to the public Toggl Track API base URL with an override

**Rationale**: The bundled Swagger has `host: localhost:8080` and `basePath: /api/v9`, which is useful for local generation but not sufficient for end users. Toggl's public docs show `https://api.track.toggl.com/api/v9` for v9 endpoints. Runtime configuration will default to that public base URL and allow `TOGGL_BASE_URL` override for tests, staging, or schema-host changes.

**Alternatives considered**:

- Use `swagger.json` host verbatim: would point default users at localhost and fail real usage.
- Hard-code public URL only: would make tests and future Toggl endpoint moves harder.

**References**:

- Toggl Track authentication/API examples: https://engineering.toggl.com/docs/track/api/authentication/

## Decision: Support BasicAuth token mode and explicit username/password mode

**Rationale**: The feature spec requires the credential pattern from the Toggl API description, and Toggl examples use HTTP Basic authentication. The server will support `TOGGL_API_TOKEN` as the primary user-facing mode, sending it with the standard token password sentinel, and also support explicit `TOGGL_USERNAME` plus `TOGGL_PASSWORD` for endpoints or users that require account credentials. Errors and logs must redact all credential values.

**Alternatives considered**:

- Token-only configuration: simpler, but may not cover password-based operations shown in Toggl docs.
- Username/password-only configuration: worse security ergonomics for normal API-token usage.

## Decision: Publish as a Python package with a console script for `uvx`

**Rationale**: `uvx` runs commands provided by Python packages in isolated environments. A package console script named `toggl-mcp` lets users run the server through `uvx toggl-mcp` after publication, or `uvx --from <source> toggl-mcp` for local/git testing when the package name and command source need to be explicit.

**Alternatives considered**:

- Require `uv run` from a checkout: useful for development, but fails the user requirement to launch through `uvx`.
- Require `python -m toggl_mcp`: works after install, but less convenient for MCP client configuration and package tool execution.

**References**:

- uv tools guide: https://docs.astral.sh/uv/guides/tools/
- uv command-running guide: https://docs.astral.sh/uv/concepts/projects/run/

## Decision: Use structured safe error envelopes

**Rationale**: MCP clients need consistent machine-readable failures and users need actionable guidance. The server will normalize validation failures, authentication errors, permission errors, missing resources, rate limits, Toggl server errors, transport errors, and unexpected response shapes into a safe envelope with no credential values.

**Alternatives considered**:

- Return raw Toggl responses directly: simpler, but may leak confusing internals and gives inconsistent MCP behavior.
- Hide all HTTP details: safe but harder to debug, especially for permission/rate-limit issues.

## Decision: Treat file and non-JSON operations as first-class edge cases

**Rationale**: `swagger.json` includes form-data/file-like operations and response media types including JSON, PDF, iCalendar, and plain text. The server will map explicit file path or text inputs to multipart requests where supported and return non-JSON responses with content type, filename hints when available, and safe encoded/text payloads.

**Alternatives considered**:

- Exclude file upload/export operations: easier but undermines full API coverage.
- Return binary data directly as text: unsafe and hard for clients to consume reliably.

## Decision: Generate documentation and coverage reports from the same operation registry

**Rationale**: The documentation quality requirement is strong enough that docs must be checked, not manually trusted. A maintainer utility will compare the operation registry against `swagger.json`, emit a capability reference, and fail if a non-deprecated operation is neither exposed nor explicitly excluded.

**Alternatives considered**:

- Hand-maintained capability reference: readable but likely to drift.
- Only rely on tests: tests can prove behavior but do not produce the user-facing reference requested by the feature.
