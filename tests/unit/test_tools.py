from __future__ import annotations

from toggl_mcp.swagger import SwaggerDocument
from toggl_mcp.tools import ToolRegistry, input_schema_for


def test_registry_excludes_deprecated_operation() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/active": {"get": {"operationId": "get-active", "responses": {"200": {}}}},
            "/old": {
                "get": {
                    "operationId": "get-old",
                    "deprecated": True,
                    "responses": {"200": {}},
                }
            },
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }
    registry = ToolRegistry(SwaggerDocument.from_mapping(raw))

    assert [tool.name for tool in registry.mcp_tools()] == ["toggl_get_active"]
    assert registry.coverage_report().deprecated_operations == ("toggl_get_old",)


def test_input_schema_groups_parameters() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/workspaces/{workspace_id}/projects": {
                "get": {
                    "operationId": "get-projects",
                    "parameters": [
                        {"name": "workspace_id", "in": "path", "required": True, "type": "integer"},
                        {"name": "page", "in": "query", "required": False, "type": "integer"},
                    ],
                    "responses": {"200": {}},
                }
            }
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }
    operation = SwaggerDocument.from_mapping(raw).operations[0]

    schema = input_schema_for(operation)

    assert schema["required"] == ["path"]
    assert schema["properties"]["path"]["required"] == ["workspace_id"]
    assert schema["properties"]["query"]["properties"]["page"]["type"] == "integer"


def test_tool_description_marks_destructive_actions() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/workspaces/{workspace_id}/projects/{project_id}": {
                "delete": {
                    "operationId": "delete-project",
                    "parameters": [
                        {"name": "workspace_id", "in": "path", "required": True, "type": "integer"},
                        {"name": "project_id", "in": "path", "required": True, "type": "integer"},
                    ],
                    "responses": {"200": {}},
                }
            }
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }
    registry = ToolRegistry(SwaggerDocument.from_mapping(raw))

    tool = registry.mcp_tools()[0]

    assert tool.annotations.destructiveHint is True
    assert "changes Toggl Track state" in tool.description
