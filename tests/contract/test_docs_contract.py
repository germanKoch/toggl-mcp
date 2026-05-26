from __future__ import annotations

from pathlib import Path

from toggl_mcp import cli


def test_docs_coverage_command_reports_schema_counts(swagger_path, capsys) -> None:
    cli.docs_main(["coverage", "--swagger", str(swagger_path), "--fail-on-drift"])

    output = capsys.readouterr().out
    assert "Swagger operations: 280" in output
    assert "Non-deprecated operations: 279" in output
    assert "MCP tools: 279" in output


def test_docs_generate_capabilities_writes_safe_reference(swagger_path, tmp_path: Path) -> None:
    output = tmp_path / "capability-reference.md"

    cli.docs_main(
        [
            "generate-capabilities",
            "--swagger",
            str(swagger_path),
            "--output",
            str(output),
        ]
    )

    text = output.read_text(encoding="utf-8")
    assert "`toggl_get_me`" in text
    assert "GET /me" in text
    assert "<your-api-token>" not in text
    assert "token-secret" not in text
