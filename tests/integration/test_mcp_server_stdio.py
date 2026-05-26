from __future__ import annotations

import base64
import time

import httpx
import pytest
from mcp import types

from toggl_mcp.client import TogglClient
from toggl_mcp.config import AppConfig
from toggl_mcp.server import create_server
from toggl_mcp.tools import ToolRegistry


@pytest.mark.asyncio
async def test_server_lists_and_calls_get_me_verification(swagger_path) -> None:
    requests: list[httpx.Request] = []

    async def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(
            200,
            json={"id": 123, "email": "person@example.test"},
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
        list_result = await server.request_handlers[types.ListToolsRequest](
            types.ListToolsRequest()
        )
        tool_names = [tool.name for tool in list_result.root.tools]

        assert "toggl_get_me" in tool_names

        call_result = await server.request_handlers[types.CallToolRequest](
            types.CallToolRequest(
                params=types.CallToolRequestParams(name="toggl_get_me", arguments={})
            )
        )

    assert call_result.root.isError is False
    assert call_result.root.structuredContent["ok"] is True
    assert call_result.root.structuredContent["data"]["id"] == 123
    assert requests[0].url == "https://api.test/api/v9/me"
    expected_auth = "Basic " + base64.b64encode(b"token-secret:api_token").decode("ascii")
    assert requests[0].headers["authorization"] == expected_auth


@pytest.mark.asyncio
async def test_server_startup_and_list_tools_performance(swagger_path) -> None:
    config = AppConfig.from_env(
        {"TOGGL_API_TOKEN": "token-secret", "TOGGL_BASE_URL": "https://api.test/api/v9"}
    )

    started_at = time.perf_counter()
    registry = ToolRegistry.from_file(str(swagger_path))
    server = create_server(config=config, registry=registry)
    list_result = await server.request_handlers[types.ListToolsRequest](types.ListToolsRequest())
    elapsed = time.perf_counter() - started_at

    assert len(list_result.root.tools) == 279
    assert elapsed < 2.0
