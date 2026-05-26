# toggl-mcp

`toggl-mcp` is a Model Context Protocol server for Toggl Track API v9. It reads
the bundled `swagger.json` as the authoritative API description and exposes
Toggl Track operations as MCP tools.

## Requirements

- Python 3.12+
- `uv` with `uvx`
- A Toggl Track account
- A Toggl API token, or an explicit username/password pair

## Install and Run

After package publication:

```bash
TOGGL_API_TOKEN="<your-api-token>" uvx toggl-mcp --transport stdio
```

Before package publication, run from a checkout:

```bash
uv sync --all-extras --dev
TOGGL_API_TOKEN="<your-api-token>" uv run toggl-mcp --transport stdio
```

Or exercise the `uvx` path from a local checkout:

```bash
TOGGL_API_TOKEN="<your-api-token>" \
uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio
```

## MCP Client Configuration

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

For local checkout testing, replace the args with:

```json
["--from", "/absolute/path/to/toggl-mcp", "toggl-mcp", "--transport", "stdio"]
```

## Configuration

Required, choose one:

- `TOGGL_API_TOKEN`
- `TOGGL_USERNAME` and `TOGGL_PASSWORD`

Optional:

- `TOGGL_BASE_URL`: defaults to `https://api.track.toggl.com/api/v9`
- `TOGGL_TIMEOUT_SECONDS`: defaults to `30`
- `TOGGL_USER_AGENT`: overrides the default user-agent
- `TOGGL_MCP_ALLOW_FILE_INPUTS=1`: allows explicit local file path inputs for upload operations
- `TOGGL_MCP_LOG_LEVEL`: logging verbosity

## Verification

1. Start the server through an MCP client.
2. List available tools.
3. Confirm `toggl_get_me` is present.
4. Invoke `toggl_get_me` with no arguments.
5. Confirm the response has `ok: true` and structured Toggl account data.

## Capability Coverage

Generate the capability reference:

```bash
uv run toggl-mcp-docs generate-capabilities --swagger swagger.json --output docs/capability-reference.md
```

Verify schema coverage:

```bash
uv run toggl-mcp-docs coverage --swagger swagger.json --fail-on-drift
```

The coverage command fails if a non-deprecated Swagger operation is neither
exposed as an MCP tool nor explicitly documented as unsupported.

## Development

```bash
uv sync --all-extras --dev
uv run pytest
uv run ruff check .
```

Live Toggl tests are skipped unless explicitly enabled:

```bash
TOGGL_API_TOKEN="<your-api-token>" TOGGL_MCP_LIVE_TESTS=1 uv run pytest -m live
```

## Documentation

- [Capability reference](docs/capability-reference.md)
- [Security](docs/security.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Schema updates](docs/schema-updates.md)
