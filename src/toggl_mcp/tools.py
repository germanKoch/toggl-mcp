"""MCP tool registry generated from the Toggl Swagger document."""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from mcp import types

from .client import TogglClient
from .errors import SafeError
from .swagger import SwaggerDocument, SwaggerOperation, SwaggerParameter

SUCCESS_OUTPUT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "ok": {"type": "boolean"},
        "operation": {"type": ["string", "null"]},
        "status_code": {"type": ["integer", "null"]},
        "content_type": {"type": ["string", "null"]},
        "data": {},
        "pagination": {"type": "object"},
        "warnings": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["ok", "operation"],
    "additionalProperties": True,
}


@dataclass(frozen=True)
class CoverageReport:
    swagger_path_count: int
    swagger_operation_count: int
    non_deprecated_operation_count: int
    tool_count: int
    deprecated_operations: tuple[str, ...]
    unsupported_operations: tuple[str, ...] = ()
    missing_documentation: tuple[str, ...] = ()

    @property
    def ok(self) -> bool:
        return not self.unsupported_operations and not self.missing_documentation

    def to_dict(self) -> dict[str, Any]:
        return {
            "swagger_path_count": self.swagger_path_count,
            "swagger_operation_count": self.swagger_operation_count,
            "non_deprecated_operation_count": self.non_deprecated_operation_count,
            "tool_count": self.tool_count,
            "deprecated_operations": list(self.deprecated_operations),
            "unsupported_operations": list(self.unsupported_operations),
            "missing_documentation": list(self.missing_documentation),
            "ok": self.ok,
        }


class ToolRegistry:
    def __init__(self, document: SwaggerDocument) -> None:
        self.document = document
        self.operations = tuple(document.non_deprecated_operations)
        self._by_tool_name = {operation.tool_name: operation for operation in self.operations}

    @classmethod
    def from_default_swagger(cls) -> ToolRegistry:
        return cls(SwaggerDocument.from_default())

    @classmethod
    def from_file(cls, path: str) -> ToolRegistry:
        return cls(SwaggerDocument.from_file(path))

    def operation(self, tool_name: str) -> SwaggerOperation:
        return self.document.operation_by_tool_name(tool_name)

    def mcp_tools(self) -> list[types.Tool]:
        return [self.to_mcp_tool(operation) for operation in self.operations]

    def to_mcp_tool(self, operation: SwaggerOperation) -> types.Tool:
        return types.Tool(
            name=operation.tool_name,
            title=operation.summary,
            description=tool_description(operation),
            inputSchema=input_schema_for(operation),
            outputSchema=SUCCESS_OUTPUT_SCHEMA,
            annotations=types.ToolAnnotations(
                title=operation.summary,
                readOnlyHint=operation.side_effect == "read",
                destructiveHint=operation.side_effect == "delete",
                idempotentHint=operation.method in {"GET", "PUT", "DELETE"},
                openWorldHint=True,
            ),
        )

    async def call_tool(
        self,
        tool_name: str,
        arguments: Mapping[str, Any] | None,
        client: TogglClient,
    ) -> dict[str, Any]:
        operation = self.operation(tool_name)
        try:
            response = await client.request_operation(operation, arguments)
            return response.to_payload(operation=operation.tool_name)
        except SafeError as exc:
            return exc.to_payload(operation=operation.tool_name)

    def coverage_report(self) -> CoverageReport:
        tools = self.mcp_tools()
        missing_docs = tuple(tool.name for tool in tools if not _has_complete_description(tool))
        return CoverageReport(
            swagger_path_count=len(self.document.raw.get("paths") or {}),
            swagger_operation_count=len(self.document.operations),
            non_deprecated_operation_count=len(self.operations),
            tool_count=len(tools),
            deprecated_operations=tuple(
                operation.tool_name for operation in self.document.deprecated_operations
            ),
            missing_documentation=missing_docs,
        )


def tool_description(operation: SwaggerOperation) -> str:
    required = [
        f"{parameter.location}.{parameter.name}"
        for parameter in operation.parameters
        if parameter.required
    ]
    optional = [
        f"{parameter.location}.{parameter.name}"
        for parameter in operation.parameters
        if not parameter.required
    ]
    parts = [
        operation.summary or operation.operation_id,
        f"Toggl: {operation.method} {operation.path_template}",
        f"Tag: {operation.tag}",
        f"Side effect: {operation.side_effect}",
        f"Required inputs: {', '.join(required) if required else 'none'}",
        f"Optional inputs: {', '.join(optional) if optional else 'none'}",
        f"Response content types: {', '.join(operation.response_media_types)}",
    ]
    if operation.side_effect in {"delete", "action"}:
        parts.append("Use carefully: this operation changes Toggl Track state.")
    return "\n".join(parts)


def input_schema_for(operation: SwaggerOperation) -> dict[str, Any]:
    properties: dict[str, Any] = {}
    required_groups: list[str] = []
    for group_name, parameters in (
        ("path", operation.path_parameters),
        ("query", operation.query_parameters),
        ("form", operation.form_parameters),
        ("files", operation.file_parameters),
    ):
        if not parameters:
            continue
        group_schema = _object_schema(parameters)
        properties[group_name] = group_schema
        if any(parameter.required for parameter in parameters):
            required_groups.append(group_name)

    if operation.body_parameter is not None:
        properties["body"] = operation.body_parameter.schema
        if operation.body_parameter.required:
            required_groups.append("body")

    return {
        "type": "object",
        "properties": properties,
        "required": required_groups,
        "additionalProperties": True,
    }


def _object_schema(parameters: tuple[SwaggerParameter, ...]) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {parameter.name: parameter.schema for parameter in parameters},
        "required": [parameter.name for parameter in parameters if parameter.required],
        "additionalProperties": False,
    }


def _has_complete_description(tool: types.Tool) -> bool:
    description = tool.description or ""
    required_phrases = (
        "Toggl:",
        "Side effect:",
        "Required inputs:",
        "Optional inputs:",
        "Response content types:",
    )
    return all(phrase in description for phrase in required_phrases)


def payload_to_text(payload: Mapping[str, Any]) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
