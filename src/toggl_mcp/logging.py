"""Logging helpers that redact configured secrets."""

from __future__ import annotations

import logging
from collections.abc import Iterable

from .errors import redact_text


class RedactingFilter(logging.Filter):
    def __init__(self, secrets: Iterable[str] = ()) -> None:
        super().__init__()
        self._secrets = tuple(s for s in secrets if s)

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = redact_text(record.msg, self._secrets)
        if record.args:
            record.args = tuple(
                redact_text(arg, self._secrets) if isinstance(arg, str) else arg
                for arg in record.args
            )
        return True


def configure_logging(level: str = "INFO", *, secrets: Iterable[str] = ()) -> None:
    root = logging.getLogger()
    root.setLevel(getattr(logging, level.upper(), logging.INFO))
    if not root.handlers:
        logging.basicConfig(level=root.level, format="%(levelname)s %(name)s: %(message)s")
    redacting_filter = RedactingFilter(secrets)
    for handler in root.handlers:
        handler.addFilter(redacting_filter)
