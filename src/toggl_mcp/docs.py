"""Documentation and coverage helpers for the Toggl MCP server."""

from __future__ import annotations

from pathlib import Path

from .tools import ToolRegistry


def coverage_markdown(registry: ToolRegistry) -> str:
    report = registry.coverage_report()
    lines = [
        "# Toggl MCP Coverage",
        "",
        f"- Swagger paths: {report.swagger_path_count}",
        f"- Swagger operations: {report.swagger_operation_count}",
        f"- Non-deprecated operations: {report.non_deprecated_operation_count}",
        f"- MCP tools: {report.tool_count}",
        f"- Deprecated operations: {len(report.deprecated_operations)}",
        f"- Missing documentation: {len(report.missing_documentation)}",
        "",
    ]
    if report.deprecated_operations:
        lines.extend(["## Deprecated Operations", ""])
        lines.extend(f"- `{name}`" for name in report.deprecated_operations)
        lines.append("")
    return "\n".join(lines)


def capability_reference_markdown(registry: ToolRegistry) -> str:
    lines = [
        "# Capability Reference",
        "",
        (
            "Generated from `swagger.json`. Safe placeholders only; no credentials are "
            "required to read this file."
        ),
        "",
        "| Tool | Toggl Operation | Side Effect | Required Inputs |",
        "|------|-----------------|-------------|-----------------|",
    ]
    for operation in registry.operations:
        required = ", ".join(
            f"{parameter.location}.{parameter.name}"
            for parameter in operation.parameters
            if parameter.required
        )
        lines.append(
            "| "
            f"`{operation.tool_name}` | "
            f"`{operation.method} {operation.path_template}` | "
            f"{operation.side_effect} | "
            f"{required or 'none'} |"
        )
    lines.append("")
    return "\n".join(lines)


def write_capability_reference(registry: ToolRegistry, output: str | Path) -> None:
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(capability_reference_markdown(registry), encoding="utf-8")
