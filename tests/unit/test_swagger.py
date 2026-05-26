from __future__ import annotations

from toggl_mcp.swagger import SwaggerDocument


def test_loads_real_swagger(swagger_path) -> None:
    document = SwaggerDocument.from_file(swagger_path)

    assert len(document.raw["paths"]) == 206
    assert len(document.operations) == 280
    assert len(document.non_deprecated_operations) == 279
    assert len(document.deprecated_operations) == 1


def test_generates_unique_names_for_missing_or_duplicate_operation_ids() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/me": {
                "get": {"operationId": "get-me", "responses": {"200": {}}},
                "post": {"operationId": "get-me", "responses": {"200": {}}},
            },
            "/desktop_login": {
                "get": {"responses": {"200": {}}},
            },
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }

    document = SwaggerDocument.from_mapping(raw)

    assert [operation.tool_name for operation in document.operations] == [
        "toggl_get_me",
        "toggl_get_me_2",
        "toggl_get_desktop_login",
    ]


def test_resolves_body_parameter_reference() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/workspaces/{workspace_id}/projects": {
                "post": {
                    "operationId": "post-project",
                    "parameters": [
                        {
                            "name": "workspace_id",
                            "in": "path",
                            "required": True,
                            "type": "integer",
                        },
                        {
                            "name": "payload",
                            "in": "body",
                            "required": True,
                            "schema": {"$ref": "#/definitions/ProjectPayload"},
                        },
                    ],
                    "responses": {"200": {}},
                }
            }
        },
        "definitions": {
            "ProjectPayload": {
                "type": "object",
                "properties": {"name": {"type": "string"}},
                "required": ["name"],
            }
        },
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }

    operation = SwaggerDocument.from_mapping(raw).operations[0]

    assert operation.body_parameter is not None
    assert operation.body_parameter.schema["properties"]["name"]["type"] == "string"
    assert operation.path_parameters[0].schema["type"] == "integer"


def test_classifies_side_effects_and_response_media_types() -> None:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/ical": {
                "get": {
                    "operationId": "get-ical",
                    "produces": ["text/calendar"],
                    "responses": {"200": {}},
                }
            },
            "/workspaces/{workspace_id}/projects/{project_id}": {
                "delete": {
                    "operationId": "delete-project",
                    "parameters": [
                        {"name": "workspace_id", "in": "path", "required": True, "type": "integer"},
                        {"name": "project_id", "in": "path", "required": True, "type": "integer"},
                    ],
                    "responses": {"200": {}},
                }
            },
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }

    read, delete = SwaggerDocument.from_mapping(raw).operations

    assert read.side_effect == "read"
    assert read.response_media_types == ("text/calendar",)
    assert delete.side_effect == "delete"
