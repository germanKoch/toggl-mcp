"""Command-line entry points for the Toggl MCP package."""

from __future__ import annotations

import argparse
import asyncio
import sys
from collections.abc import Sequence
from pathlib import Path

from .config import AppConfig
from .docs import capability_reference_markdown, coverage_markdown, write_capability_reference
from .errors import SafeError
from .logging import configure_logging
from .server import run_stdio, run_streamable_http
from .tools import ToolRegistry


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="toggl-mcp")
    parser.add_argument("--transport", choices=["stdio", "streamable-http"], default="stdio")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--log-level", default=None)
    args = parser.parse_args(argv)

    try:
        config = AppConfig.from_env()
        if args.log_level:
            config = AppConfig(
                base_url=config.base_url,
                api_token=config.api_token,
                username=config.username,
                password=config.password,
                timeout_seconds=config.timeout_seconds,
                user_agent=config.user_agent,
                log_level=args.log_level,
                allow_file_inputs=config.allow_file_inputs,
            ).validate()
        configure_logging(config.log_level, secrets=config.credential.secret_values)
        if args.transport == "stdio":
            asyncio.run(run_stdio(config))
        else:
            asyncio.run(run_streamable_http(config, host=args.host, port=args.port))
    except (SafeError, ValueError) as exc:
        print(f"toggl-mcp: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


def docs_main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="toggl-mcp-docs")
    subparsers = parser.add_subparsers(dest="command", required=True)

    coverage_parser = subparsers.add_parser("coverage")
    coverage_parser.add_argument("--swagger", default="swagger.json")
    coverage_parser.add_argument("--fail-on-drift", action="store_true")

    generate_parser = subparsers.add_parser("generate-capabilities")
    generate_parser.add_argument("--swagger", default="swagger.json")
    generate_parser.add_argument("--output", required=True)

    args = parser.parse_args(argv)
    registry = ToolRegistry.from_file(args.swagger)
    if args.command == "coverage":
        report = registry.coverage_report()
        print(coverage_markdown(registry))
        if args.fail_on_drift and not report.ok:
            raise SystemExit(1)
        return
    if args.command == "generate-capabilities":
        write_capability_reference(registry, Path(args.output))
        print(capability_reference_markdown(registry))
        return
    parser.error("unknown command")
