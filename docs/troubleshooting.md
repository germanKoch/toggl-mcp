# Troubleshooting

## Server Does Not Start

- Confirm `uvx` is installed and available in the MCP client's PATH.
- Confirm the MCP config uses `uvx toggl-mcp --transport stdio`.
- For local checkout testing, use `uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio`.

## Missing Credentials

Set one of:

- `TOGGL_API_TOKEN`
- `TOGGL_USERNAME` and `TOGGL_PASSWORD`

The server exits before starting the MCP transport when credentials are missing.

## Authentication or Authorization Failures

- Check that the API token is current.
- Confirm the user has access to the target workspace or organization.
- Confirm `TOGGL_BASE_URL` points to the expected Toggl API host.

## Validation Failures

Use the generated capability reference to confirm required `path`, `query`,
`body`, `form`, and `files` inputs for the tool being invoked.

## Rate Limits

Rate-limit errors include a safe `retry_after` value when Toggl provides one.
Retry after that interval.

## Schema Drift

If Toggl changes an endpoint or response shape, update `swagger.json` and run:

```bash
uv run toggl-mcp-docs coverage --swagger swagger.json --fail-on-drift
uv run pytest
```
