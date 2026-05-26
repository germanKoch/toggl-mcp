"""Credential handling for Toggl Track BasicAuth."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Self

API_TOKEN_PASSWORD = "api_token"


class CredentialMode(StrEnum):
    API_TOKEN = "api_token"
    BASIC = "basic"


@dataclass(frozen=True, repr=False)
class TogglCredential:
    """Secret material used for Toggl BasicAuth.

    The dataclass intentionally suppresses repr output so accidental assertion or log
    failures do not include the raw credential values.
    """

    mode: CredentialMode
    username: str
    password: str
    redacted_label: str

    @classmethod
    def from_values(
        cls,
        *,
        api_token: str | None = None,
        username: str | None = None,
        password: str | None = None,
    ) -> Self:
        api_token = _clean(api_token)
        username = _clean(username)
        password = _clean(password)

        if api_token:
            return cls(
                mode=CredentialMode.API_TOKEN,
                username=api_token,
                password=API_TOKEN_PASSWORD,
                redacted_label="api_token:<redacted>",
            )
        if username and password:
            return cls(
                mode=CredentialMode.BASIC,
                username=username,
                password=password,
                redacted_label=f"{_redact_username(username)}:<redacted>",
            )
        raise ValueError("Provide TOGGL_API_TOKEN or both TOGGL_USERNAME and TOGGL_PASSWORD")

    @property
    def secret_values(self) -> tuple[str, ...]:
        values = [self.username, self.password]
        if self.password == API_TOKEN_PASSWORD:
            values.remove(API_TOKEN_PASSWORD)
        return tuple(v for v in values if v)

    def __repr__(self) -> str:
        return f"TogglCredential(mode={self.mode.value!r}, redacted_label={self.redacted_label!r})"


def _clean(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    return value or None


def _redact_username(username: str) -> str:
    if "@" not in username:
        return "<redacted>"
    name, domain = username.split("@", 1)
    prefix = name[:1] or "*"
    return f"{prefix}***@{domain}"
