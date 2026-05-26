# Local uvx Example

Use this form before the package is published:

```bash
TOGGL_API_TOKEN="<your-api-token>" \
uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio
```

For an MCP client, use:

```json
{
  "mcpServers": {
    "toggl-local": {
      "command": "uvx",
      "args": [
        "--from",
        "/absolute/path/to/toggl-mcp",
        "toggl-mcp",
        "--transport",
        "stdio"
      ],
      "env": {
        "TOGGL_API_TOKEN": "<your-api-token>"
      }
    }
  }
}
```
