from __future__ import annotations

import subprocess
import sys

import pytest

from toggl_mcp import cli


def test_toggl_mcp_missing_credentials_fails_safely(
    clean_env: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as excinfo:
        cli.main(["--transport", "stdio"])

    assert excinfo.value.code == 2
    captured = capsys.readouterr()
    assert "TOGGL_API_TOKEN" in captured.err
    assert "token-secret" not in captured.err


def test_toggl_mcp_stdio_invokes_server_with_config(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    called = {}

    async def fake_run_stdio(config):
        called["base_url"] = config.base_url
        called["credential"] = config.credential.redacted_label

    monkeypatch.setenv("TOGGL_API_TOKEN", "token-secret")
    monkeypatch.setattr(cli, "run_stdio", fake_run_stdio)

    cli.main(["--transport", "stdio"])

    assert called == {
        "base_url": "https://api.track.toggl.com/api/v9",
        "credential": "api_token:<redacted>",
    }
    assert "token-secret" not in capsys.readouterr().err


def test_console_scripts_show_help() -> None:
    for command in ("toggl-mcp", "toggl-mcp-docs"):
        result = subprocess.run(
            ["uv", "run", command, "--help"],
            check=False,
            text=True,
            capture_output=True,
        )

        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert sys.executable
