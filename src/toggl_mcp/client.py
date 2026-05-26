"""HTTP boundary for Toggl Track requests."""

from __future__ import annotations

import base64
import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import quote

import httpx

from .config import AppConfig
from .errors import ErrorCategory, SafeError, category_for_status, suggested_action_for
from .swagger import SwaggerOperation, SwaggerParameter


@dataclass(frozen=True)
class TogglRequest:
    method: str
    url: str
    query_params: Mapping[str, Any] = field(default_factory=dict)
    json_body: Any = None
    form_data: Mapping[str, Any] = field(default_factory=dict)
    files: Mapping[str, Any] = field(default_factory=dict)
    headers: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class TogglResponse:
    status_code: int
    content_type: str
    data: Any = None
    headers: Mapping[str, str] = field(default_factory=dict)
    pagination: Mapping[str, Any] = field(default_factory=dict)
    raw_text: str | None = None
    encoded_content: str | None = None
    warnings: tuple[str, ...] = ()

    def to_payload(self, *, operation: str) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "ok": True,
            "operation": operation,
            "status_code": self.status_code,
            "content_type": self.content_type,
            "data": self.data,
            "pagination": dict(self.pagination),
            "warnings": list(self.warnings),
        }
        if self.raw_text is not None:
            payload["raw_text"] = self.raw_text
        if self.encoded_content is not None:
            payload["encoded_content"] = self.encoded_content
        return payload


class TogglClient:
    def __init__(
        self,
        config: AppConfig,
        *,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.config = config
        self.credential = config.credential
        self._http_client = http_client

    def prepare_request(
        self,
        operation: SwaggerOperation,
        arguments: Mapping[str, Any] | None = None,
    ) -> TogglRequest:
        arguments = arguments or {}
        path_args = _group(arguments, "path")
        query_args = _group(arguments, "query")
        form_args = _group(arguments, "form")
        files_args = _group(arguments, "files")

        path = operation.path_template
        query_params: dict[str, Any] = {}
        form_data: dict[str, Any] = {}
        files: dict[str, Any] = {}
        json_body: Any = None

        for parameter in operation.parameters:
            value = _argument_value(
                arguments,
                parameter,
                path_args,
                query_args,
                form_args,
                files_args,
            )
            if parameter.required and value is None:
                raise SafeError(
                    category=ErrorCategory.VALIDATION,
                    message=f"Missing required parameter: {parameter.name}",
                    operation=operation.tool_name,
                    suggested_action=(
                        "Provide the required parameter in the documented input group."
                    ),
                    details={"parameter": parameter.name, "location": parameter.location},
                )
            if value is None:
                continue
            if parameter.location == "path":
                path = path.replace("{" + parameter.name + "}", quote(str(value), safe=""))
            elif parameter.location == "query":
                query_params[parameter.name] = value
            elif parameter.location == "body":
                json_body = value
            elif parameter.location == "formData" and parameter.is_file:
                files[parameter.name] = self._prepare_file(parameter, value)
            elif parameter.location == "formData":
                form_data[parameter.name] = value

        if "{" in path:
            raise SafeError(
                category=ErrorCategory.VALIDATION,
                message=f"Missing path parameter for {operation.path_template}",
                operation=operation.tool_name,
                suggested_action="Provide all required path parameters.",
            )

        return TogglRequest(
            method=operation.method,
            url=f"{self.config.base_url.rstrip('/')}/{path.lstrip('/')}",
            query_params=query_params,
            json_body=json_body,
            form_data=form_data,
            files=files,
            headers={
                "Accept": ", ".join(operation.response_media_types or ("application/json",)),
                "User-Agent": self.config.user_agent,
            },
        )

    async def request_operation(
        self,
        operation: SwaggerOperation,
        arguments: Mapping[str, Any] | None = None,
    ) -> TogglResponse:
        request = self.prepare_request(operation, arguments)
        close_client = self._http_client is None
        client = self._http_client or httpx.AsyncClient(timeout=self.config.timeout_seconds)
        try:
            response = await client.request(
                request.method,
                request.url,
                params=request.query_params,
                json=request.json_body,
                data=request.form_data or None,
                files=request.files or None,
                headers=request.headers,
                auth=httpx.BasicAuth(self.credential.username, self.credential.password),
            )
        except httpx.HTTPError as exc:
            raise SafeError(
                category=ErrorCategory.TRANSPORT,
                message="Failed to reach Toggl Track.",
                operation=operation.tool_name,
                suggested_action=suggested_action_for(ErrorCategory.TRANSPORT),
                details={"error": exc.__class__.__name__},
            ) from exc
        finally:
            if close_client:
                await client.aclose()

        if response.status_code >= 400:
            raise safe_error_from_response(operation, response)
        return normalize_response(response)

    def _prepare_file(self, parameter: SwaggerParameter, value: Any) -> Any:
        if not self.config.allow_file_inputs:
            raise SafeError(
                category=ErrorCategory.VALIDATION,
                message=f"File inputs are disabled for parameter: {parameter.name}",
                suggested_action=(
                    "Set TOGGL_MCP_ALLOW_FILE_INPUTS=1 if this operation should read "
                    "local files."
                ),
                details={"parameter": parameter.name},
            )
        path = Path(str(value)).expanduser()
        if not path.is_file():
            raise SafeError(
                category=ErrorCategory.VALIDATION,
                message=f"File input does not exist: {parameter.name}",
                suggested_action="Provide an existing local file path.",
                details={"parameter": parameter.name},
            )
        return (path.name, path.read_bytes())


def normalize_response(response: httpx.Response) -> TogglResponse:
    content_type = response.headers.get("content-type", "application/octet-stream").split(";")[0]
    safe_headers = _safe_headers(response.headers)
    pagination = _pagination_from_headers(response.headers)
    if response.status_code == 204 or not response.content:
        return TogglResponse(
            status_code=response.status_code,
            content_type=content_type,
            data=None,
            headers=safe_headers,
            pagination=pagination,
        )
    if content_type == "application/json":
        try:
            data = response.json()
        except json.JSONDecodeError as exc:
            raise SafeError(
                category=ErrorCategory.SCHEMA_MISMATCH,
                message="Toggl returned invalid JSON.",
                suggested_action=suggested_action_for(ErrorCategory.SCHEMA_MISMATCH),
            ) from exc
        return TogglResponse(
            status_code=response.status_code,
            content_type=content_type,
            data=data,
            headers=safe_headers,
            pagination=pagination,
        )
    if content_type in {"text/plain", "text/calendar"}:
        return TogglResponse(
            status_code=response.status_code,
            content_type=content_type,
            data=None,
            headers=safe_headers,
            pagination=pagination,
            raw_text=response.text,
        )
    encoded = base64.b64encode(response.content).decode("ascii")
    return TogglResponse(
        status_code=response.status_code,
        content_type=content_type,
        data=None,
        headers=safe_headers,
        pagination=pagination,
        encoded_content=encoded,
        warnings=(f"Returned {content_type} as base64 encoded content.",),
    )


def safe_error_from_response(operation: SwaggerOperation, response: httpx.Response) -> SafeError:
    category = category_for_status(response.status_code)
    detail: Any
    try:
        detail = response.json()
    except json.JSONDecodeError:
        detail = response.text[:500]
    return SafeError(
        category=category,
        message=f"Toggl request failed with HTTP {response.status_code}.",
        status_code=response.status_code,
        operation=operation.tool_name,
        suggested_action=suggested_action_for(category),
        retry_after=response.headers.get("retry-after"),
        details={"response": detail},
    )


def _argument_value(
    arguments: Mapping[str, Any],
    parameter: SwaggerParameter,
    path_args: Mapping[str, Any],
    query_args: Mapping[str, Any],
    form_args: Mapping[str, Any],
    files_args: Mapping[str, Any],
) -> Any:
    if parameter.location == "path":
        return path_args.get(parameter.name, arguments.get(parameter.name))
    if parameter.location == "query":
        return query_args.get(parameter.name, arguments.get(parameter.name))
    if parameter.location == "body":
        return arguments.get("body", arguments.get(parameter.name))
    if parameter.location == "formData" and parameter.is_file:
        return files_args.get(parameter.name, arguments.get(parameter.name))
    if parameter.location == "formData":
        return form_args.get(parameter.name, arguments.get(parameter.name))
    return arguments.get(parameter.name)


def _group(arguments: Mapping[str, Any], name: str) -> Mapping[str, Any]:
    value = arguments.get(name)
    return value if isinstance(value, Mapping) else {}


def _safe_headers(headers: Mapping[str, str]) -> dict[str, str]:
    return {
        key.lower(): value
        for key, value in headers.items()
        if key.lower() in {"retry-after", "x-next-id", "x-per-page", "x-total-count"}
    }


def _pagination_from_headers(headers: Mapping[str, str]) -> dict[str, Any]:
    pagination: dict[str, Any] = {}
    for key in ("x-next-id", "x-per-page", "x-total-count"):
        if key in headers:
            pagination[key] = headers[key]
    return pagination
