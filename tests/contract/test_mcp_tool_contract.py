from __future__ import annotations

from toggl_mcp.swagger import SwaggerDocument
from toggl_mcp.tools import ToolRegistry


def test_real_swagger_exposes_all_non_deprecated_operations(swagger_path) -> None:
    registry = ToolRegistry.from_file(str(swagger_path))
    tools = registry.mcp_tools()
    names = [tool.name for tool in tools]

    assert len(tools) == 279
    assert len(names) == len(set(names))
    assert "toggl_get_workspace_groups" not in names
    assert len(SwaggerDocument.from_file(swagger_path).deprecated_operations) == 1


def test_each_tool_has_complete_metadata(swagger_path) -> None:
    registry = ToolRegistry.from_file(str(swagger_path))

    for tool in registry.mcp_tools():
        assert tool.name.startswith("toggl_")
        assert tool.description
        assert "Toggl:" in tool.description
        assert "Side effect:" in tool.description
        assert "Required inputs:" in tool.description
        assert "Optional inputs:" in tool.description
        assert tool.inputSchema["type"] == "object"
        assert tool.outputSchema["properties"]["ok"]["type"] == "boolean"


def test_coverage_report_matches_schema_snapshot(swagger_path) -> None:
    report = ToolRegistry.from_file(str(swagger_path)).coverage_report()

    assert report.swagger_path_count == 206
    assert report.swagger_operation_count == 280
    assert report.non_deprecated_operation_count == 279
    assert report.tool_count == 279
    assert report.missing_documentation == ()
