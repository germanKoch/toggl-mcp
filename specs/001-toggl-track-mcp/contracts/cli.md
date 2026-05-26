# Contract: CLI and uvx Execution

## Console Scripts

The package exposes these commands:

- `toggl-mcp`: starts the MCP server.
- `toggl-mcp-docs`: maintainer utility for coverage checks and generated documentation.

## `toggl-mcp`

```text
toggl-mcp [--transport stdio|streamable-http] [--host HOST] [--port PORT] [--log-level LEVEL]
```

### Required Environment

One of:

- `TOGGL_API_TOKEN`
- `TOGGL_USERNAME` and `TOGGL_PASSWORD`

### Optional Environment

- `TOGGL_BASE_URL`: defaults to `https://api.track.toggl.com/api/v9`.
- `TOGGL_TIMEOUT_SECONDS`: HTTP timeout.
- `TOGGL_USER_AGENT`: custom user-agent suffix.
- `TOGGL_MCP_ALLOW_FILE_INPUTS`: enables file path inputs for Swagger file-upload operations.
- `TOGGL_MCP_LOG_LEVEL`: logging verbosity.

### Behavior

- `stdio` is the default transport for MCP client process launch.
- `streamable-http` is available for local testing and clients that explicitly support it.
- Startup validates configuration and loads bundled `swagger.json`.
- Startup fails with a safe actionable error when credentials are missing or the Swagger document is invalid.
- Credential values are never written to stdout, stderr, logs, or structured error payloads.

## `toggl-mcp-docs coverage`

```text
toggl-mcp-docs coverage --swagger swagger.json [--fail-on-drift]
```

### Behavior

- Parses the Swagger document.
- Counts total, deprecated, supported, unsupported, and undocumented operations.
- Exits non-zero when any non-deprecated operation lacks a tool or explicit unsupported rationale.

## `toggl-mcp-docs generate-capabilities`

```text
toggl-mcp-docs generate-capabilities --swagger swagger.json --output docs/capability-reference.md
```

### Behavior

- Generates a capability reference from the same operation registry used by `toggl-mcp`.
- Includes tool name, Toggl method/path, purpose, required inputs, optional inputs, side-effect classification, and output summary.
- Uses safe placeholders only.
