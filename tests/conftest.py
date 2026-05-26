"""Shared test fixtures."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SWAGGER_PATH = PROJECT_ROOT / "swagger.json"


@pytest.fixture
def swagger_path() -> Path:
    return SWAGGER_PATH


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in (
        "TOGGL_API_TOKEN",
        "TOGGL_USERNAME",
        "TOGGL_PASSWORD",
        "TOGGL_BASE_URL",
        "TOGGL_TIMEOUT_SECONDS",
        "TOGGL_USER_AGENT",
        "TOGGL_MCP_ALLOW_FILE_INPUTS",
        "TOGGL_MCP_LOG_LEVEL",
        "TOGGL_MCP_LIVE_TESTS",
    ):
        monkeypatch.delenv(name, raising=False)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if os.getenv("TOGGL_MCP_LIVE_TESTS") == "1":
        return
    skip_live = pytest.mark.skip(reason="set TOGGL_MCP_LIVE_TESTS=1 to run live Toggl tests")
    for item in items:
        if "live" in item.keywords:
            item.add_marker(skip_live)
