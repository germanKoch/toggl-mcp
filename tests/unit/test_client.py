from __future__ import annotations

import httpx
import pytest

from toggl_mcp.client import TogglClient, normalize_response
from toggl_mcp.config import AppConfig
from toggl_mcp.errors import SafeError
from toggl_mcp.swagger import SwaggerDocument


def _operation():
    raw = {
        "swagger": "2.0",
        "paths": {
            "/workspaces/{workspace_id}/projects": {
                "post": {
                    "operationId": "post-project",
                    "parameters": [
                        {"name": "workspace_id", "in": "path", "required": True, "type": "integer"},
                        {"name": "active", "in": "query", "required": False, "type": "boolean"},
                        {
                            "name": "payload",
                            "in": "body",
                            "required": True,
                            "schema": {"type": "object"},
                        },
                    ],
                    "responses": {"200": {}},
                }
            }
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }
    return SwaggerDocument.from_mapping(raw).operations[0]


def test_prepare_request_maps_path_query_and_body() -> None:
    config = AppConfig.from_env({"TOGGL_API_TOKEN": "token", "TOGGL_BASE_URL": "https://api.test"})
    request = TogglClient(config).prepare_request(
        _operation(),
        {"path": {"workspace_id": 7}, "query": {"active": True}, "body": {"name": "Project"}},
    )

    assert request.method == "POST"
    assert request.url == "https://api.test/workspaces/7/projects"
    assert request.query_params == {"active": True}
    assert request.json_body == {"name": "Project"}


def test_prepare_request_rejects_missing_required_parameter() -> None:
    config = AppConfig.from_env({"TOGGL_API_TOKEN": "token"})

    with pytest.raises(SafeError, match="Missing required parameter"):
        TogglClient(config).prepare_request(_operation(), {"body": {"name": "Project"}})


def test_normalize_json_response() -> None:
    response = httpx.Response(200, json={"id": 1}, headers={"content-type": "application/json"})

    normalized = normalize_response(response)

    assert normalized.data == {"id": 1}
    assert normalized.content_type == "application/json"
