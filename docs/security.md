# Security

## Credential Handling

Supply credentials through environment variables or MCP client configuration:

- `TOGGL_API_TOKEN`
- `TOGGL_USERNAME` and `TOGGL_PASSWORD`

Do not commit `.env` files, real API tokens, passwords, workspace IDs,
organization IDs, or exported account data.

## Redaction Expectations

The server must not write these values to stdout, stderr, logs, generated docs,
coverage reports, or test snapshots:

- API tokens
- Passwords
- Authorization headers
- Raw request bodies that may contain user-entered secrets

## Destructive Operations

MCP tool descriptions classify side effects. Tools generated from `DELETE`
operations are marked destructive. Action operations such as exports, approvals,
invitations, uploads, token changes, and avatar changes must be treated as
state-changing even when they are not simple create/update/delete operations.

## File Inputs

File-upload operations require explicit local file paths and are disabled by
default. Set `TOGGL_MCP_ALLOW_FILE_INPUTS=1` only when the MCP client and user
intend the server to read local files.
