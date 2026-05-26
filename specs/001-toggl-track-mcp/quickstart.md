# Quickstart: Toggl Track MCP Server

This quickstart defines the expected developer and user flow for the implementation.

## Prerequisites

- Python 3.12+
- `uv` with `uvx` available
- A Toggl Track account
- A Toggl API token or BasicAuth username/password pair

## Local Development Setup

```bash
uv sync --all-extras --dev
uv run pytest
uv run ruff check .
```

## Run From the Repository During Development

```bash
TOGGL_API_TOKEN="<your-api-token>" \
uv run toggl-mcp --transport stdio
```

## Run Through uvx After Packaging

```bash
TOGGL_API_TOKEN="<your-api-token>" \
uvx toggl-mcp --transport stdio
```

If the command name needs to be resolved from a local path or git source before publication:

```bash
TOGGL_API_TOKEN="<your-api-token>" \
uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio
```

## MCP Client Configuration Example

```json
{
  "mcpServers": {
    "toggl": {
      "command": "uvx",
      "args": ["toggl-mcp", "--transport", "stdio"],
      "env": {
        "TOGGL_API_TOKEN": "<your-api-token>"
      }
    }
  }
}
```

## Verification Workflow

1. Start the server through the MCP client.
2. List available MCP tools.
3. Confirm tools include `toggl_get_me` or the generated equivalent for `GET /me`.
4. Invoke the read-only identity verification tool.
5. Confirm the response includes structured Toggl account data and no secret values.

## Maintainer Coverage Check

```bash
uv run toggl-mcp-docs coverage --swagger swagger.json
uv run toggl-mcp-docs generate-capabilities --swagger swagger.json --output docs/capability-reference.md
```

The coverage command must fail if any non-deprecated Swagger operation is neither exposed as an MCP tool nor documented as unsupported with a rationale.

## Test Strategy

```bash
uv run pytest tests/unit
uv run pytest tests/contract
uv run pytest tests/integration
```

Live Toggl tests must be opt-in and skipped by default:

```bash
TOGGL_API_TOKEN="<your-api-token>" TOGGL_MCP_LIVE_TESTS=1 uv run pytest tests/integration -m live
```

## Security Checks

- Never commit `.env` files or real Toggl tokens.
- Do not paste real workspace IDs or personal account data into docs.
- Verify logs and error responses redact credentials.
- Keep destructive Toggl actions clearly marked in tool descriptions.
