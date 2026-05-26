"""Safe structured errors for MCP responses."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class ErrorCategory(StrEnum):
    VALIDATION = "validation"
    AUTHENTICATION = "authentication"
    AUTHORIZATION = "authorization"
    NOT_FOUND = "not_found"
    RATE_LIMIT = "rate_limit"
    TOGGL_ERROR = "toggl_error"
    TRANSPORT = "transport"
    SCHEMA_MISMATCH = "schema_mismatch"
    INTERNAL = "internal"


@dataclass
class SafeError(Exception):
    category: ErrorCategory
    message: str
    status_code: int | None = None
    operation: str | None = None
    suggested_action: str | None = None
    retry_after: str | None = None
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        Exception.__init__(self, self.message)

    def to_payload(self, *, operation: str | None = None) -> dict[str, Any]:
        return {
            "ok": False,
            "operation": operation or self.operation,
            "category": self.category.value,
            "status_code": self.status_code,
            "message": self.message,
            "suggested_action": self.suggested_action,
            "retry_after": self.retry_after,
            "details": dict(self.details),
        }


def category_for_status(status_code: int) -> ErrorCategory:
    if status_code in {400, 409, 422}:
        return ErrorCategory.VALIDATION
    if status_code == 401:
        return ErrorCategory.AUTHENTICATION
    if status_code == 403:
        return ErrorCategory.AUTHORIZATION
    if status_code == 404:
        return ErrorCategory.NOT_FOUND
    if status_code == 429:
        return ErrorCategory.RATE_LIMIT
    if status_code >= 500:
        return ErrorCategory.TOGGL_ERROR
    return ErrorCategory.TOGGL_ERROR


def suggested_action_for(category: ErrorCategory) -> str:
    return {
        ErrorCategory.VALIDATION: "Check required inputs and documented parameter values.",
        ErrorCategory.AUTHENTICATION: "Check TOGGL_API_TOKEN or username/password configuration.",
        ErrorCategory.AUTHORIZATION: (
            "Confirm the credential has access to the requested Toggl resource."
        ),
        ErrorCategory.NOT_FOUND: (
            "Confirm the Toggl resource identifier and workspace or organization scope."
        ),
        ErrorCategory.RATE_LIMIT: (
            "Wait and retry the request after the Toggl rate-limit window resets."
        ),
        ErrorCategory.TOGGL_ERROR: "Retry later or check Toggl service status.",
        ErrorCategory.TRANSPORT: "Check network connectivity and TOGGL_BASE_URL.",
        ErrorCategory.SCHEMA_MISMATCH: "Refresh swagger.json or report a schema mismatch.",
        ErrorCategory.INTERNAL: (
            "Report this server error with the operation name and safe details."
        ),
    }[category]


def redact_text(text: str, secrets: tuple[str, ...] = ()) -> str:
    redacted = text
    for secret in sorted((s for s in secrets if s), key=len, reverse=True):
        redacted = redacted.replace(secret, "<redacted>")
    return redacted
