from __future__ import annotations

from toggl_mcp.errors import ErrorCategory, SafeError, category_for_status, redact_text


def test_safe_error_payload_shape() -> None:
    error = SafeError(
        category=ErrorCategory.AUTHENTICATION,
        message="Nope",
        status_code=401,
        operation="toggl_get_me",
        suggested_action="Fix credentials",
    )

    assert error.to_payload() == {
        "ok": False,
        "operation": "toggl_get_me",
        "category": "authentication",
        "status_code": 401,
        "message": "Nope",
        "suggested_action": "Fix credentials",
        "retry_after": None,
        "details": {},
    }


def test_status_category_mapping() -> None:
    assert category_for_status(400) is ErrorCategory.VALIDATION
    assert category_for_status(401) is ErrorCategory.AUTHENTICATION
    assert category_for_status(403) is ErrorCategory.AUTHORIZATION
    assert category_for_status(404) is ErrorCategory.NOT_FOUND
    assert category_for_status(429) is ErrorCategory.RATE_LIMIT
    assert category_for_status(500) is ErrorCategory.TOGGL_ERROR


def test_redact_text_replaces_secret_values() -> None:
    assert redact_text("token abc password xyz", ("abc", "xyz")) == (
        "token <redacted> password <redacted>"
    )
