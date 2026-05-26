# Data Model: Toggl Track MCP Server

## AppConfig

Represents runtime configuration loaded from environment variables and MCP client configuration.

**Fields**:

- `base_url`: Toggl API base URL. Defaults to `https://api.track.toggl.com/api/v9`.
- `api_token`: Optional Toggl API token.
- `username`: Optional BasicAuth username.
- `password`: Optional BasicAuth password.
- `timeout_seconds`: HTTP timeout for Toggl requests.
- `user_agent`: User-agent string sent to Toggl.
- `log_level`: Runtime logging verbosity.
- `allow_file_inputs`: Enables explicit local file path reads for Swagger file-upload operations.

**Validation Rules**:

- Must provide either `api_token` or both `username` and `password`.
- Credential values must never be serialized in logs, errors, generated docs, or test snapshots.
- `base_url` must be an HTTP or HTTPS URL and must not include credentials.

## TogglCredential

Represents the secret material used for Toggl BasicAuth.

**Fields**:

- `mode`: `api_token` or `basic`.
- `username`: BasicAuth username sent over HTTP.
- `password`: BasicAuth password sent over HTTP.
- `redacted_label`: Safe display label for diagnostics.

**Validation Rules**:

- `api_token` mode derives BasicAuth from `TOGGL_API_TOKEN` and the API-token password sentinel.
- `basic` mode requires explicit username and password.
- Raw values are excluded from `repr`, structured errors, and logs.

## SwaggerDocument

Represents the bundled Swagger 2.0 document.

**Fields**:

- `swagger_version`
- `info_title`
- `info_version`
- `host`
- `base_path`
- `security_definitions`
- `definitions`
- `paths`

**Relationships**:

- Contains many `SwaggerOperation` records.
- Supplies schema definitions referenced by operation parameters and responses.

**Validation Rules**:

- Must parse as JSON.
- Must include `paths`, `definitions`, and BasicAuth security metadata.
- Must normalize duplicate or missing operation IDs into stable unique MCP tool names.

## SwaggerOperation

Represents one Toggl API operation from `swagger.json`.

**Fields**:

- `operation_id`: Swagger operation ID, if present.
- `tool_name`: Stable MCP tool name derived from operation ID or method/path.
- `method`: HTTP method.
- `path_template`: Toggl API path template.
- `tag`: Primary Swagger tag.
- `summary`: Human-readable description.
- `deprecated`: Whether the operation is deprecated.
- `parameters`: Path, query, header, body, or form parameters.
- `request_media_type`: Expected request content type.
- `response_media_types`: Possible response content types.
- `side_effect`: `read`, `create`, `update`, `delete`, or `action`.

**Relationships**:

- Converts to one `McpToolDefinition` when non-deprecated and supported.
- Dispatches through `TogglRequest`.

**Validation Rules**:

- Deprecated operations are excluded from active tools and included in coverage reports.
- Missing operation IDs must still produce deterministic names.
- Path parameters must be required.

## McpToolDefinition

Represents a discoverable MCP tool exposed to clients.

**Fields**:

- `name`
- `title`
- `description`
- `input_schema`
- `output_schema`
- `annotations`
- `operation`

**Relationships**:

- Wraps exactly one `SwaggerOperation`.
- Uses `ToolInvocation` as call input.

**Validation Rules**:

- `name` must be unique and MCP-safe.
- `description` must state purpose, side effect, and relevant Toggl scope.
- `input_schema` must include required path/body/form fields and optional query controls.

## ToolInvocation

Represents arguments from an MCP client for one tool call.

**Fields**:

- `tool_name`
- `arguments`
- `request_id`

**Validation Rules**:

- Required inputs must be present before Toggl request dispatch.
- Unknown fields are rejected unless the operation schema explicitly permits free-form objects.
- File inputs require explicit file-support configuration and must be local paths supplied by the caller.

## TogglRequest

Represents a prepared HTTP request to Toggl Track.

**Fields**:

- `method`
- `url`
- `query_params`
- `json_body`
- `form_data`
- `files`
- `headers`
- `timeout`

**Relationships**:

- Created from `SwaggerOperation` and `ToolInvocation`.
- Executed by `TogglClient`.

**Validation Rules**:

- Path placeholders must be fully substituted.
- Request must include BasicAuth.
- Secret values must not appear in URL query strings unless Toggl explicitly documents such a parameter.

## TogglResponse

Represents normalized successful Toggl output.

**Fields**:

- `status_code`
- `content_type`
- `data`
- `headers`
- `pagination`
- `raw_text`
- `encoded_content`

**Validation Rules**:

- JSON responses return parsed structured data.
- Text responses return text with content type.
- Binary responses return safe encoded content and metadata.
- Sensitive headers are excluded.

## SafeError

Represents a safe structured failure returned through MCP.

**Fields**:

- `category`: `validation`, `authentication`, `authorization`, `not_found`, `rate_limit`, `toggl_error`, `transport`, `schema_mismatch`, or `internal`.
- `message`
- `status_code`
- `operation`
- `retry_after`
- `suggested_action`
- `details`

**Validation Rules**:

- Must not include credential values.
- Must include enough operation context for troubleshooting.
- Must preserve rate-limit retry hints when available.

## CoverageReport

Represents schema-to-MCP alignment for maintainers and documentation.

**Fields**:

- `swagger_path_count`
- `swagger_operation_count`
- `non_deprecated_operation_count`
- `tool_count`
- `deprecated_operations`
- `unsupported_operations`
- `missing_documentation`
- `generated_at`

**Validation Rules**:

- Fails validation if any non-deprecated operation lacks either an MCP tool or explicit unsupported rationale.
- Fails validation if generated capability documentation omits required metadata.

## DocumentationArtifact

Represents user-facing or maintainer-facing generated or hand-written docs.

**Fields**:

- `path`
- `purpose`
- `generated`
- `source_inputs`
- `last_verified`

**Validation Rules**:

- Examples must use safe placeholders only.
- `uvx` commands must be executable as written after package publication or with documented local/git `--from` form.
- Capability reference must be generated from the same registry used by the MCP server.
