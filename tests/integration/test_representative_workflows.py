from __future__ import annotations

import httpx
import pytest
from mcp import types

from toggl_mcp.client import TogglClient
from toggl_mcp.config import AppConfig
from toggl_mcp.server import create_server
from toggl_mcp.tools import ToolRegistry


@pytest.mark.asyncio
async def test_representative_toggl_workflows(swagger_path) -> None:
    seen: list[tuple[str, str]] = []

    async def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.method, request.url.path))
        if request.url.path.endswith("/projects/403"):
            return httpx.Response(403, json={"error": "forbidden"})
        return httpx.Response(
            200,
            json={"method": request.method, "path": request.url.path},
            headers={"content-type": "application/json"},
        )

    config = AppConfig.from_env(
        {"TOGGL_API_TOKEN": "token-secret", "TOGGL_BASE_URL": "https://api.test/api/v9"}
    )
    registry = ToolRegistry.from_file(str(swagger_path))
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as http_client:
        server = create_server(
            config=config,
            registry=registry,
            client=TogglClient(config, http_client=http_client),
        )

        async def call(name: str, arguments: dict) -> dict:
            result = await server.request_handlers[types.CallToolRequest](
                types.CallToolRequest(
                    params=types.CallToolRequestParams(name=name, arguments=arguments)
                )
            )
            return result.root.structuredContent

        identity = await call("toggl_get_me", {})
        workspaces = await call("toggl_get_workspaces", {})
        project_create = await call(
            "toggl_post_workspace_project_create",
            {"path": {"workspace_id": 1}, "body": {"name": "Safe Placeholder Project"}},
        )
        time_entry_create = await call(
            "toggl_post_workspace_time_entries",
            {"path": {"workspace_id": 1}, "body": {"description": "Safe placeholder"}},
        )
        report = await call("toggl_get_shared_report", {"path": {"workspace_id": 1}})
        forbidden = await call(
            "toggl_delete_workspace_project",
            {"path": {"workspace_id": 1, "project_id": 403}},
        )

    assert identity["ok"] is True
    assert workspaces["ok"] is True
    assert project_create["ok"] is True
    assert time_entry_create["ok"] is True
    assert report["ok"] is True
    assert forbidden["ok"] is False
    assert forbidden["category"] == "authorization"
    assert ("GET", "/api/v9/me") in seen
    assert ("POST", "/api/v9/workspaces/1/projects") in seen
    assert ("POST", "/api/v9/workspaces/1/time_entries") in seen
