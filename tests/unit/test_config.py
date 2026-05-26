from __future__ import annotations

import pytest

from toggl_mcp.auth import CredentialMode
from toggl_mcp.config import DEFAULT_BASE_URL, AppConfig


def test_config_uses_api_token_mode(clean_env: None) -> None:
    config = AppConfig.from_env({"TOGGL_API_TOKEN": "token-123"})

    assert config.base_url == DEFAULT_BASE_URL
    assert config.credential.mode is CredentialMode.API_TOKEN
    assert config.credential.username == "token-123"
    assert config.credential.password == "api_token"


def test_config_uses_basic_mode(clean_env: None) -> None:
    config = AppConfig.from_env(
        {
            "TOGGL_USERNAME": "person@example.test",
            "TOGGL_PASSWORD": "secret",
            "TOGGL_BASE_URL": "https://example.test/api/v9",
            "TOGGL_TIMEOUT_SECONDS": "5",
            "TOGGL_MCP_ALLOW_FILE_INPUTS": "true",
        }
    )

    assert config.base_url == "https://example.test/api/v9"
    assert config.timeout_seconds == 5
    assert config.allow_file_inputs is True
    assert config.credential.mode is CredentialMode.BASIC


def test_config_rejects_missing_credentials(clean_env: None) -> None:
    with pytest.raises(ValueError, match="TOGGL_API_TOKEN"):
        AppConfig.from_env({})


def test_config_rejects_base_url_with_credentials(clean_env: None) -> None:
    with pytest.raises(ValueError, match="must not include credentials"):
        AppConfig.from_env(
            {
                "TOGGL_API_TOKEN": "token",
                "TOGGL_BASE_URL": "https://user:pass@example.test/api/v9",
            }
        )
