# Schema Updates

`swagger.json` is the authoritative API description for this server.

## Update Process

1. Replace `swagger.json` with the new Toggl Track API description.
2. Run the coverage check.
3. Regenerate the capability reference.
4. Run the full test suite.
5. Review the generated diff for unexpected operation removals, new destructive operations, or renamed tools.

```bash
uv run toggl-mcp-docs coverage --swagger swagger.json --fail-on-drift
uv run toggl-mcp-docs generate-capabilities --swagger swagger.json --output docs/capability-reference.md
uv run pytest
uv run ruff check .
```

## Release Checklist

- Capability coverage reports 100% of non-deprecated operations exposed or explicitly unsupported.
- Documentation contains only safe placeholders.
- `uvx --from /absolute/path/to/toggl-mcp toggl-mcp --transport stdio` starts locally.
- Live tests, if run, use a dedicated test Toggl workspace.
