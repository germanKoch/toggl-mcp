from __future__ import annotations

import pytest

from toggl_mcp.auth import CredentialMode, TogglCredential


def test_api_token_credential_uses_api_token_password() -> None:
    credential = TogglCredential.from_values(api_token="tok-secret")

    assert credential.mode is CredentialMode.API_TOKEN
    assert credential.username == "tok-secret"
    assert credential.password == "api_token"
    assert credential.secret_values == ("tok-secret",)


def test_basic_credential_redacts_repr() -> None:
    credential = TogglCredential.from_values(username="user@example.test", password="pw-secret")

    assert credential.mode is CredentialMode.BASIC
    assert "pw-secret" not in repr(credential)
    assert "user@example.test" not in repr(credential)


def test_credential_requires_complete_values() -> None:
    with pytest.raises(ValueError, match="TOGGL_API_TOKEN"):
        TogglCredential.from_values(username="user@example.test")
