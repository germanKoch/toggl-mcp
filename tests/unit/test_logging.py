from __future__ import annotations

import logging

from toggl_mcp.logging import RedactingFilter


def test_redacting_filter_removes_secrets_from_message() -> None:
    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="token-secret",
        args=(),
        exc_info=None,
    )

    assert RedactingFilter(["token-secret"]).filter(record) is True
    assert record.msg == "<redacted>"
