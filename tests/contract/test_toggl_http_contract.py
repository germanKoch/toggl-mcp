from __future__ import annotations

from pathlib import Path

import httpx
import pytest

from toggl_mcp.client import TogglClient, normalize_response, safe_error_from_response
from toggl_mcp.config import AppConfig
from toggl_mcp.errors import ErrorCategory
from toggl_mcp.swagger import SwaggerDocument


def _document() -> SwaggerDocument:
    raw = {
        "swagger": "2.0",
        "paths": {
            "/workspaces/{workspace_id}/imports": {
                "post": {
                    "operationId": "post-import",
                    "parameters": [
                        {"name": "workspace_id", "in": "path", "required": True, "type": "integer"},
                        {"name": "dry_run", "in": "query", "required": False, "type": "boolean"},
                        {"name": "metadata", "in": "formData", "required": True, "type": "string"},
                        {"name": "file", "in": "formData", "required": True, "type": "file"},
                    ],
                    "responses": {"200": {}},
                }
            }
        },
        "definitions": {},
        "securityDefinitions": {"BasicAuth": {"type": "basic"}},
    }
    return SwaggerDocument.from_mapping(raw)


def test_request_mapping_supports_path_query_form_and_file(tmp_path: Path) -> None:
    upload = tmp_path / "upload.txt"
    upload.write_text("payload", encoding="utf-8")
    config = AppConfig.from_env(
        {
            "TOGGL_API_TOKEN": "token",
            "TOGGL_BASE_URL": "https://api.test/api/v9",
            "TOGGL_MCP_ALLOW_FILE_INPUTS": "1",
        }
    )
    operation = _document().operations[0]

    request = TogglClient(config).prepare_request(
        operation,
        {
            "path": {"workspace_id": 11},
            "query": {"dry_run": True},
            "form": {"metadata": "safe"},
            "files": {"file": str(upload)},
        },
    )

    assert request.url == "https://api.test/api/v9/workspaces/11/imports"
    assert request.query_params == {"dry_run": True}
    assert request.form_data == {"metadata": "safe"}
    assert request.files["file"][0] == "upload.txt"


def test_file_inputs_are_disabled_by_default(tmp_path: Path) -> None:
    upload = tmp_path / "upload.txt"
    upload.write_text("payload", encoding="utf-8")
    config = AppConfig.from_env({"TOGGL_API_TOKEN": "token"})

    with pytest.raises(Exception, match="File inputs are disabled"):
        TogglClient(config).prepare_request(
            _document().operations[0],
            {
                "path": {"workspace_id": 11},
                "form": {"metadata": "safe"},
                "files": {"file": str(upload)},
            },
        )


def test_response_mapping_supports_text_and_binary() -> None:
    text = normalize_response(
        httpx.Response(200, text="calendar", headers={"content-type": "text/calendar"})
    )
    binary = normalize_response(
        httpx.Response(200, content=b"pdf", headers={"content-type": "application/pdf"})
    )

    assert text.raw_text == "calendar"
    assert binary.encoded_content
    assert binary.data is None


def test_error_mapping_preserves_rate_limit_retry_hint() -> None:
    operation = _document().operations[0]
    response = httpx.Response(429, json={"error": "slow down"}, headers={"retry-after": "60"})

    error = safe_error_from_response(operation, response)

    assert error.category is ErrorCategory.RATE_LIMIT
    assert error.retry_after == "60"
