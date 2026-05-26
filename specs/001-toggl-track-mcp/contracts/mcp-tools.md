# Contract: MCP Tools

## Tool Coverage

The server exposes one MCP tool for each supported non-deprecated operation in `swagger.json`.

Current schema snapshot:

- Swagger paths: 206
- Swagger operations: 280
- Deprecated operations: 1
- Target non-deprecated operations: 279
- Tags: 47

Deprecated operations are excluded from active tools and listed in generated coverage output.

## Tool Naming

Tool names use this format:

```text
toggl_<normalized_operation_id>
```

When `operationId` is missing or duplicated, the name is derived deterministically from method and path:

```text
toggl_<method>_<normalized_path>
```

Names must be lowercase, stable, unique, and limited to MCP-safe characters.

## Tool Description

Every tool description includes:

- Toggl operation summary
- HTTP method and path
- Primary tag/resource area
- Side-effect classification
- Required inputs
- Optional inputs
- Expected response content types
- Notes for permissions, pagination, filters, or destructive behavior when known

## Input Schema

Tool input schemas are generated from Swagger parameters and body schemas:

```json
{
  "type": "object",
  "properties": {
    "path": {
      "type": "object",
      "description": "Path parameters"
    },
    "query": {
      "type": "object",
      "description": "Query parameters"
    },
    "body": {
      "type": "object",
      "description": "JSON request body"
    },
    "form": {
      "type": "object",
      "description": "Form-data fields"
    },
    "files": {
      "type": "object",
      "description": "Explicit local file paths for file-upload parameters"
    }
  },
  "required": []
}
```

The exact required fields are derived per operation. Unknown fields are rejected unless the Swagger schema allows additional properties.

## Output Schema

Successful tool calls return:

```json
{
  "ok": true,
  "operation": "toggl_get_me",
  "status_code": 200,
  "content_type": "application/json",
  "data": {},
  "pagination": {},
  "warnings": []
}
```

Non-JSON content returns `raw_text` or `encoded_content` plus content metadata instead of `data`.

## Error Schema

Failed tool calls return a safe structured error:

```json
{
  "ok": false,
  "operation": "toggl_get_me",
  "category": "authentication",
  "status_code": 403,
  "message": "Toggl rejected the configured credential.",
  "suggested_action": "Check TOGGL_API_TOKEN or username/password configuration.",
  "retry_after": null,
  "details": {}
}
```

Credential values must not appear in any field.

## Side-Effect Classification

- `read`: `GET`, `HEAD`, and metadata-only operations.
- `create`: `POST` operations that create resources.
- `update`: `PUT` or `PATCH` operations.
- `delete`: `DELETE` operations.
- `action`: operations that trigger workflow actions, exports, approvals, invitations, uploads, or token changes.

Destructive and action tools must clearly state the side effect in their descriptions.
