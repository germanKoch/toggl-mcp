"""Low-level MCP server assembly."""

from __future__ import annotations

import contextlib
import json
from collections.abc import AsyncIterator

import uvicorn
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from starlette.applications import Starlette
from starlette.routing import Mount

from . import __version__
from .client import TogglClient
from .config import AppConfig
from .tools import ToolRegistry, payload_to_text


def create_server(
    *,
    config: AppConfig,
    registry: ToolRegistry | None = None,
    client: TogglClient | None = None,
) -> Server:
    registry = registry or ToolRegistry.from_default_swagger()
    client = client or TogglClient(config)
    app: Server = Server("toggl-mcp", version=__version__)

    @app.list_tools()
    async def list_tools() -> list[types.Tool]:
        return registry.mcp_tools()

    @app.call_tool()
    async def call_tool(name: str, arguments: dict[str, object]) -> types.CallToolResult:
        payload = await registry.call_tool(name, arguments, client)
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=payload_to_text(payload))],
            structuredContent=json.loads(json.dumps(payload)),
            isError=not bool(payload.get("ok")),
        )

    return app


async def run_stdio(config: AppConfig) -> None:
    server = create_server(config=config)
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


async def run_streamable_http(config: AppConfig, *, host: str, port: int) -> None:
    server = create_server(config=config)
    manager = StreamableHTTPSessionManager(server, json_response=True, stateless=True)

    @contextlib.asynccontextmanager
    async def lifespan(app: Starlette) -> AsyncIterator[None]:
        async with manager.run():
            yield

    app = Starlette(routes=[Mount("/mcp", app=manager.handle_request)], lifespan=lifespan)
    uvicorn_config = uvicorn.Config(app, host=host, port=port, log_level="info")
    await uvicorn.Server(uvicorn_config).serve()
