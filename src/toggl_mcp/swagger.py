"""Swagger 2.0 loading and operation normalization."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path
from typing import Any, ClassVar, Self

from .errors import ErrorCategory, SafeError

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}


@dataclass(frozen=True)
class SwaggerParameter:
    name: str
    location: str
    required: bool
    schema: dict[str, Any]
    description: str = ""

    @property
    def is_file(self) -> bool:
        return self.location == "formData" and (
            self.schema.get("type") == "file" or self.schema.get("format") == "binary"
        )


@dataclass(frozen=True)
class SwaggerOperation:
    operation_id: str
    tool_name: str
    method: str
    path_template: str
    tag: str
    summary: str
    description: str
    deprecated: bool
    parameters: tuple[SwaggerParameter, ...]
    request_media_type: str | None
    response_media_types: tuple[str, ...]
    responses: Mapping[str, Any] = field(default_factory=dict)

    @property
    def side_effect(self) -> str:
        if self.method in {"GET", "HEAD", "OPTIONS"}:
            return "read"
        if self.method == "DELETE":
            return "delete"
        if self.method in {"PUT", "PATCH"}:
            return "update"
        if self.method == "POST":
            action_words = (
                "approve",
                "avatar",
                "export",
                "invite",
                "login",
                "reset",
                "upload",
                "use_gravatar",
            )
            source = f"{self.operation_id} {self.path_template}".lower()
            if any(word in source for word in action_words):
                return "action"
            return "create"
        return "action"

    @property
    def path_parameters(self) -> tuple[SwaggerParameter, ...]:
        return tuple(p for p in self.parameters if p.location == "path")

    @property
    def query_parameters(self) -> tuple[SwaggerParameter, ...]:
        return tuple(p for p in self.parameters if p.location == "query")

    @property
    def form_parameters(self) -> tuple[SwaggerParameter, ...]:
        return tuple(p for p in self.parameters if p.location == "formData" and not p.is_file)

    @property
    def file_parameters(self) -> tuple[SwaggerParameter, ...]:
        return tuple(p for p in self.parameters if p.is_file)

    @property
    def body_parameter(self) -> SwaggerParameter | None:
        return next((p for p in self.parameters if p.location == "body"), None)


@dataclass(frozen=True)
class SwaggerDocument:
    raw: Mapping[str, Any]
    operations: tuple[SwaggerOperation, ...]

    SWAGGER_RESOURCE: ClassVar[str] = "swagger.json"

    @classmethod
    def from_default(cls) -> Self:
        try:
            with resources.files("toggl_mcp").joinpath(cls.SWAGGER_RESOURCE).open("rb") as handle:
                return cls.from_mapping(json.load(handle))
        except FileNotFoundError:
            return cls.from_file(Path(__file__).resolve().parents[2] / "swagger.json")

    @classmethod
    def from_file(cls, path: str | Path) -> Self:
        with Path(path).open("r", encoding="utf-8") as handle:
            return cls.from_mapping(json.load(handle))

    @classmethod
    def from_mapping(cls, raw: Mapping[str, Any]) -> Self:
        _validate_raw(raw)
        definitions = raw.get("definitions") or {}
        operations: list[SwaggerOperation] = []
        name_counts: dict[str, int] = {}

        for path_template, path_item in (raw.get("paths") or {}).items():
            inherited_parameters = path_item.get("parameters", [])
            for method, operation_raw in path_item.items():
                if method.lower() not in HTTP_METHODS:
                    continue
                operation_id = operation_raw.get("operationId") or f"{method}-{path_template}"
                base_tool_name = f"toggl_{_normalize_identifier(operation_id)}"
                if not base_tool_name.strip("_"):
                    base_tool_name = f"toggl_{_normalize_identifier(method + '-' + path_template)}"
                occurrence = name_counts.get(base_tool_name, 0) + 1
                name_counts[base_tool_name] = occurrence
                tool_name = base_tool_name if occurrence == 1 else f"{base_tool_name}_{occurrence}"

                all_parameters = [*inherited_parameters, *(operation_raw.get("parameters") or [])]
                parameters = tuple(
                    _parse_parameter(parameter, definitions) for parameter in all_parameters
                )
                operations.append(
                    SwaggerOperation(
                        operation_id=operation_id or f"{method}-{path_template}",
                        tool_name=tool_name,
                        method=method.upper(),
                        path_template=path_template,
                        tag=(operation_raw.get("tags") or ["untagged"])[0],
                        summary=operation_raw.get("summary") or operation_id or path_template,
                        description=operation_raw.get("description") or "",
                        deprecated=bool(operation_raw.get("deprecated", False)),
                        parameters=parameters,
                        request_media_type=_request_media_type(operation_raw, parameters),
                        response_media_types=tuple(
                            operation_raw.get("produces") or ["application/json"]
                        ),
                        responses=operation_raw.get("responses") or {},
                    )
                )
        return cls(raw=raw, operations=tuple(operations))

    @property
    def non_deprecated_operations(self) -> tuple[SwaggerOperation, ...]:
        return tuple(operation for operation in self.operations if not operation.deprecated)

    @property
    def deprecated_operations(self) -> tuple[SwaggerOperation, ...]:
        return tuple(operation for operation in self.operations if operation.deprecated)

    def operation_by_tool_name(self, tool_name: str) -> SwaggerOperation:
        for operation in self.operations:
            if operation.tool_name == tool_name:
                return operation
        raise SafeError(
            category=ErrorCategory.VALIDATION,
            message=f"Unknown Toggl MCP tool: {tool_name}",
            operation=tool_name,
            suggested_action="Call list_tools and use one of the returned tool names.",
        )


def _validate_raw(raw: Mapping[str, Any]) -> None:
    if raw.get("swagger") != "2.0":
        raise SafeError(
            category=ErrorCategory.SCHEMA_MISMATCH,
            message="swagger.json must be a Swagger 2.0 document",
        )
    for key in ("paths", "definitions", "securityDefinitions"):
        if key not in raw:
            raise SafeError(
                category=ErrorCategory.SCHEMA_MISMATCH,
                message=f"swagger.json is missing required key: {key}",
            )
    if "BasicAuth" not in (raw.get("securityDefinitions") or {}):
        raise SafeError(
            category=ErrorCategory.SCHEMA_MISMATCH,
            message="swagger.json must define BasicAuth security",
        )


def _parse_parameter(
    parameter: Mapping[str, Any],
    definitions: Mapping[str, Any],
) -> SwaggerParameter:
    schema = parameter.get("schema")
    if schema is None:
        schema = {k: v for k, v in parameter.items() if k in {"type", "format", "items", "enum"}}
    schema = _resolve_schema(schema or {"type": "string"}, definitions)
    return SwaggerParameter(
        name=parameter["name"],
        location=parameter["in"],
        required=bool(parameter.get("required", False)),
        schema=schema,
        description=parameter.get("description") or "",
    )


def _resolve_schema(
    schema: Mapping[str, Any],
    definitions: Mapping[str, Any],
    seen: frozenset[str] = frozenset(),
) -> dict[str, Any]:
    if "$ref" in schema:
        ref = str(schema["$ref"])
        name = ref.removeprefix("#/definitions/")
        if name in seen:
            return {"type": "object", "description": f"Circular reference to {name}"}
        resolved = definitions.get(name)
        if not isinstance(resolved, Mapping):
            return {"type": "object", "description": f"Unresolved reference {ref}"}
        merged = {**resolved, **{k: v for k, v in schema.items() if k != "$ref"}}
        return _resolve_schema(merged, definitions, seen | {name})

    result: dict[str, Any] = {}
    for key, value in schema.items():
        if key == "properties" and isinstance(value, Mapping):
            result[key] = {
                prop_name: _resolve_schema(prop_schema, definitions, seen)
                for prop_name, prop_schema in value.items()
                if isinstance(prop_schema, Mapping)
            }
        elif key == "items" and isinstance(value, Mapping):
            result[key] = _resolve_schema(value, definitions, seen)
        elif key in {"type", "format", "enum", "required", "description", "additionalProperties"}:
            result[key] = value
    if result.get("type") == "file":
        result = {"type": "string", "format": "binary"}
    if not result:
        result["type"] = "object"
    return result


def _request_media_type(
    operation_raw: Mapping[str, Any],
    parameters: tuple[SwaggerParameter, ...],
) -> str | None:
    consumes = operation_raw.get("consumes")
    if consumes:
        return consumes[0]
    if any(parameter.is_file for parameter in parameters):
        return "multipart/form-data"
    if any(parameter.location == "formData" for parameter in parameters):
        return "application/x-www-form-urlencoded"
    if any(parameter.location == "body" for parameter in parameters):
        return "application/json"
    return None


def _normalize_identifier(value: str) -> str:
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", value).strip("_").lower()
    return re.sub(r"_+", "_", normalized)
