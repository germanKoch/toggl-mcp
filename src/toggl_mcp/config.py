"""Runtime configuration for the Toggl MCP server."""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Self
from urllib.parse import urlparse

from .auth import TogglCredential

DEFAULT_BASE_URL = "https://api.track.toggl.com/api/v9"
DEFAULT_TIMEOUT_SECONDS = 30.0
DEFAULT_USER_AGENT = "toggl-mcp/0.1.0"


@dataclass(frozen=True)
class AppConfig:
    base_url: str = DEFAULT_BASE_URL
    api_token: str | None = None
    username: str | None = None
    password: str | None = None
    timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS
    user_agent: str = DEFAULT_USER_AGENT
    log_level: str = "INFO"
    allow_file_inputs: bool = False

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> Self:
        source = os.environ if env is None else env
        timeout_raw = source.get("TOGGL_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT_SECONDS))
        try:
            timeout = float(timeout_raw)
        except ValueError as exc:
            raise ValueError("TOGGL_TIMEOUT_SECONDS must be a number") from exc
        return cls(
            base_url=source.get("TOGGL_BASE_URL", DEFAULT_BASE_URL),
            api_token=source.get("TOGGL_API_TOKEN"),
            username=source.get("TOGGL_USERNAME"),
            password=source.get("TOGGL_PASSWORD"),
            timeout_seconds=timeout,
            user_agent=source.get("TOGGL_USER_AGENT", DEFAULT_USER_AGENT),
            log_level=source.get("TOGGL_MCP_LOG_LEVEL", source.get("TOGGL_LOG_LEVEL", "INFO")),
            allow_file_inputs=_parse_bool(source.get("TOGGL_MCP_ALLOW_FILE_INPUTS")),
        ).validate()

    def validate(self) -> Self:
        parsed = urlparse(self.base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("TOGGL_BASE_URL must be an HTTP or HTTPS URL")
        if parsed.username or parsed.password:
            raise ValueError("TOGGL_BASE_URL must not include credentials")
        if self.timeout_seconds <= 0:
            raise ValueError("TOGGL_TIMEOUT_SECONDS must be greater than zero")
        _ = self.credential
        return self

    @property
    def credential(self) -> TogglCredential:
        return TogglCredential.from_values(
            api_token=self.api_token,
            username=self.username,
            password=self.password,
        )

    @property
    def safe_summary(self) -> dict[str, object]:
        return {
            "base_url": self.base_url,
            "credential": self.credential.redacted_label,
            "timeout_seconds": self.timeout_seconds,
            "user_agent": self.user_agent,
            "log_level": self.log_level,
            "allow_file_inputs": self.allow_file_inputs,
        }


def _parse_bool(value: str | None) -> bool:
    if value is None:
        return False
    return value.strip().lower() in {"1", "true", "yes", "on"}
