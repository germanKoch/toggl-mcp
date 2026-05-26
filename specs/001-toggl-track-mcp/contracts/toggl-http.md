# Contract: Toggl HTTP Boundary

## Base URL

Default:

```text
https://api.track.toggl.com/api/v9
```

Override:

```text
TOGGL_BASE_URL=<custom-url>
```

The bundled `swagger.json` remains authoritative for paths, parameters, and schemas. Runtime base URL configuration controls the host used for actual HTTP requests.

## Authentication

All Toggl requests use HTTP Basic authentication.

Supported modes:

- API token mode: `TOGGL_API_TOKEN`
- Explicit BasicAuth mode: `TOGGL_USERNAME` and `TOGGL_PASSWORD`

Credential values are never included in logs, errors, generated docs, coverage reports, or test snapshots.

## Request Mapping

Swagger operation fields map to HTTP requests as follows:

- Path parameters replace `{name}` placeholders in the operation path.
- Query parameters are serialized according to Swagger type metadata.
- Body parameters are sent as JSON.
- Form parameters are sent as form or multipart data.
- File parameters require explicit local file paths and file-input support.
- Request timeout is configurable and defaults to a documented safe value.

## Response Mapping

Supported response content types:

- `application/json`: parsed into structured `data`.
- `text/plain`: returned as `raw_text`.
- `text/calendar`: returned as `raw_text` with content type.
- `application/pdf`: returned as `encoded_content` with content type and size metadata.

Unexpected content types are returned as encoded content with a warning.

## Error Mapping

HTTP and transport failures map to safe MCP error categories:

- `400` and local schema failures: `validation`
- `401` or credential rejection: `authentication`
- `403`: `authorization`
- `404`: `not_found`
- `409`: `validation`
- `429`: `rate_limit`
- `5xx`: `toggl_error`
- Timeout, DNS, TLS, or connection errors: `transport`
- Response shape mismatches: `schema_mismatch`

Rate-limit responses preserve retry hints when Toggl provides them.

## Observability

Logs may include:

- Tool name
- HTTP method
- Toggl path template
- Status code
- Duration
- Safe error category

Logs must not include:

- API tokens
- Passwords
- Authorization headers
- Raw request bodies that may contain user-entered secrets
- Private account or workspace data unless explicitly emitted by a requested tool response
