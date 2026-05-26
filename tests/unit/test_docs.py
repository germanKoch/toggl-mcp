from __future__ import annotations

from toggl_mcp.docs import capability_reference_markdown, coverage_markdown
from toggl_mcp.tools import ToolRegistry


def test_coverage_markdown_contains_counts(swagger_path) -> None:
    text = coverage_markdown(ToolRegistry.from_file(str(swagger_path)))

    assert "Swagger paths: 206" in text
    assert "MCP tools: 279" in text


def test_capability_reference_contains_required_metadata(swagger_path) -> None:
    text = capability_reference_markdown(ToolRegistry.from_file(str(swagger_path)))

    assert "| Tool | Toggl Operation | Side Effect | Required Inputs |" in text
    assert "`toggl_get_me`" in text
    assert "token-secret" not in text
