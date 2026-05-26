# Repository Guidelines

## Project Structure & Module Organization

This repository currently contains the project metadata in `pyproject.toml` and the Toggl API description in `swagger.json`. Keep implementation code under `src/toggl_mcp/` so package imports are stable and do not depend on the working directory. Put tests under `tests/`, mirroring the source layout where practical, for example `tests/test_client.py` for `src/toggl_mcp/client.py`.

Recommended layout:

```text
src/toggl_mcp/     Python package code
tests/             Unit and integration tests
swagger.json       Toggl API schema/reference asset
```

## Build, Test, and Development Commands

Use Python 3.12 or newer, matching `pyproject.toml`.

- `python -m venv .venv`: create a local virtual environment.
- `source .venv/bin/activate`: activate the environment on macOS/Linux.
- `pip install -e .`: install the package in editable mode once package code exists.
- `python -m pytest`: run the test suite once `pytest` is added.

If project tooling is added later, prefer exposing common workflows through `pyproject.toml` scripts or documented commands here.

## Coding Style & Naming Conventions

Write idiomatic Python with 4-space indentation and type hints for public functions. Use `snake_case` for modules, functions, variables, and test files; use `PascalCase` for classes; use `UPPER_SNAKE_CASE` for constants. Keep API-facing code separated from MCP server/tool wiring so Toggl client behavior is easy to test independently.

No formatter or linter is configured yet. If adding one, prefer standard tools such as `ruff` for linting/formatting and keep configuration in `pyproject.toml`.

## Testing Guidelines

No test framework is configured yet. Use `pytest` when tests are introduced. Name files `test_*.py` and test functions `test_*`. Keep network-dependent tests opt-in or mocked by default, especially for Toggl API calls. Store reusable fixtures in `tests/conftest.py`.

## Commit & Pull Request Guidelines

The current Git history only shows `project init`, so no detailed convention exists yet. Use short, imperative commit messages such as `add toggl client` or `document setup commands`.

Pull requests should include a concise summary, testing performed, and any configuration or schema changes. Link related issues when available. For user-visible behavior changes, include an example command or request/response snippet.

## Security & Configuration Tips

Do not commit API tokens, workspace IDs, or local `.env` files. Keep secrets in environment variables and document required variable names without sample real values.

## Active Technologies
- Python 3.12+ + Official MCP Python SDK (`mcp`), `httpx`, `pydantic`, `jsonschema`, `typer` for local documentation/coverage utilities, `pytest`, `pytest-httpx`, `ruff` (001-toggl-track-mcp)
- N/A for runtime persistence; packaged `swagger.json` is read-only reference data (001-toggl-track-mcp)

## Recent Changes
- 001-toggl-track-mcp: Added Python 3.12+ + Official MCP Python SDK (`mcp`), `httpx`, `pydantic`, `jsonschema`, `typer` for local documentation/coverage utilities, `pytest`, `pytest-httpx`, `ruff`
