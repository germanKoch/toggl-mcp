# Feature Specification: Toggl Track MCP Server

**Feature Branch**: `001-toggl-track-mcp`  
**Created**: 2026-05-26  
**Status**: Draft  
**Input**: User description: "Нам необходимо реализовать mcp для toggl track, апи которого полностью описан в swagger.json. Документация к mcp должна быть идеальной, и сам mcp должен запускаться через uvx"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Launch and Connect to Toggl Track (Priority: P1)

A developer or AI-agent user can add the server to an MCP client, launch it through a single `uvx` command, provide their Toggl Track credential securely, and verify that the connection can access their Toggl Track account.

**Why this priority**: Without a reliable install, launch, and authentication flow, none of the Toggl Track capabilities are usable.

**Independent Test**: Can be fully tested by following the documented first-run instructions from a clean machine profile, launching the server through `uvx`, and completing a read-only account or workspace discovery action.

**Acceptance Scenarios**:

1. **Given** a user has a valid Toggl Track credential and an MCP client, **When** they follow the documented `uvx` setup, **Then** the MCP client connects to the server and can perform a read-only verification action.
2. **Given** a required credential is missing or invalid, **When** the server starts or receives a Toggl Track request, **Then** the user receives a clear, actionable error that does not expose secrets.
3. **Given** the server is launched from outside the repository, **When** the user runs the documented command, **Then** the server starts without requiring a manual local checkout.

---

### User Story 2 - Use Toggl Track Capabilities Through MCP (Priority: P2)

An MCP client can discover and use Toggl Track capabilities for the resources and actions described by the repository's `swagger.json`, including common time tracking, workspace, project, client, tag, task, report, organization, and user workflows.

**Why this priority**: The primary value is making Toggl Track available to MCP clients with broad, schema-aligned coverage rather than only a small hand-picked subset.

**Independent Test**: Can be tested by comparing the discovered MCP capability set against `swagger.json` and completing representative read, create, update, and delete workflows in a test Toggl Track account.

**Acceptance Scenarios**:

1. **Given** `swagger.json` describes a Toggl Track operation, **When** an MCP client requests available capabilities, **Then** the operation is represented by a discoverable capability or documented as intentionally unsupported with a reason.
2. **Given** a user provides valid input for a Toggl Track action, **When** the MCP client invokes the corresponding capability, **Then** the action is completed and the response includes the relevant Toggl Track result data.
3. **Given** a user provides invalid input, lacks permission, or targets a missing resource, **When** the MCP client invokes a capability, **Then** the response explains the failure in a consistent, actionable format.

---

### User Story 3 - Rely on Complete Documentation (Priority: P3)

A first-time user or maintainer can understand what the server does, how to install and run it, how credentials are handled, how each capability maps to Toggl Track behavior, and how to troubleshoot common failures without reading the source code.

**Why this priority**: The user explicitly requires excellent documentation, and MCP servers are only practical when setup, capability discovery, and operational boundaries are obvious.

**Independent Test**: Can be tested by asking a reviewer unfamiliar with the repository to configure the server, run a verification request, execute one common workflow, and identify where to find troubleshooting and security guidance using only the documentation.

**Acceptance Scenarios**:

1. **Given** a new user opens the repository or package page, **When** they read the documentation, **Then** they can find installation, `uvx` launch, MCP client configuration, credential setup, and verification steps.
2. **Given** a user wants to choose the correct Toggl Track capability, **When** they consult the documentation and MCP metadata, **Then** they can understand required inputs, optional inputs, side effects, and expected outputs.
3. **Given** a maintainer updates `swagger.json`, **When** they consult the documentation, **Then** they can determine how to refresh capability coverage and verify that documentation remains aligned.

### Edge Cases

- Missing, malformed, expired, or revoked Toggl Track credentials.
- Credentials or workspace identifiers accidentally included in user input, logs, error messages, or examples.
- Toggl Track returns permission, subscription, validation, conflict, rate-limit, server, or unavailable-service errors.
- `swagger.json` includes operations that are deprecated, unavailable for some account plans, or require permissions the current user does not have.
- Toggl Track list responses require pagination, filtering, date ranges, or workspace scoping.
- Destructive actions are invoked with ambiguous, missing, or mismatched resource identifiers.
- API response shapes differ from the documented schema or include unknown fields.
- The server is launched through `uvx` before required configuration is available.
- Users run the server from different MCP clients with different configuration formats.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide an MCP-compatible server for Toggl Track that can be launched by end users through a documented `uvx` command.
- **FR-002**: The system MUST use the repository's `swagger.json` as the authoritative source for Toggl Track API coverage and schema expectations.
- **FR-003**: The system MUST expose a discoverable MCP capability for every non-deprecated Toggl Track operation described in `swagger.json`, unless an operation is explicitly documented as unsupported with a rationale.
- **FR-004**: Each exposed capability MUST include a clear name, human-readable description, required inputs, optional inputs, validation rules, side-effect classification, and expected result shape.
- **FR-005**: Users MUST be able to configure Toggl Track credentials without editing source files or committing secrets.
- **FR-006**: The system MUST authenticate Toggl Track requests using the credential pattern documented by the Toggl API description.
- **FR-007**: The system MUST validate required inputs, supported value types, and documented constraints before attempting a Toggl Track action whenever the schema provides enough information.
- **FR-008**: The system MUST return successful Toggl Track results in a structured format that MCP clients can read, summarize, and pass to users.
- **FR-009**: The system MUST return failures in a consistent structured format that includes what failed, likely cause, and recommended user action while excluding sensitive credential values.
- **FR-010**: The system MUST support common Toggl Track workflows across account identity, workspaces, organizations, clients, projects, tasks, tags, time entries, reports, saved reports, approvals, dashboards, user management, and subscription-related resources when those workflows are present in `swagger.json`.
- **FR-011**: The system MUST clearly identify capabilities that create, update, delete, approve, invite, export, or otherwise change Toggl Track state before they are invoked.
- **FR-012**: The system MUST preserve pagination, filtering, date range, sorting, and workspace scoping controls where the Toggl Track operation supports them.
- **FR-013**: The system MUST provide a read-only verification capability or documented verification workflow that confirms the server can reach Toggl Track with the configured credential.
- **FR-014**: Documentation MUST cover the project purpose, supported Toggl Track API version, installation, `uvx` launch, MCP client configuration, credential handling, security expectations, capability reference, practical examples, troubleshooting, testing, release process, and schema update process.
- **FR-015**: Documentation examples MUST avoid real credentials, real private workspace identifiers, and any secret-looking placeholder values.
- **FR-016**: The system MUST include a way for maintainers to verify that exposed MCP capabilities and documentation remain aligned with `swagger.json`.

### Key Entities

- **MCP User**: A developer, AI-agent operator, or automation user who configures an MCP client to interact with Toggl Track.
- **MCP Client**: The application that launches or connects to the server and invokes Toggl Track capabilities on behalf of the user.
- **Toggl Credential**: The user-provided secret used to authorize Toggl Track requests; must be handled without storage in source-controlled files.
- **Toggl Account**: The authenticated user's Toggl Track identity, profile, preferences, organizations, and accessible workspaces.
- **Workspace**: A Toggl Track work area that scopes many resources, including projects, clients, tags, tasks, reports, and time entries.
- **Organization**: A Toggl Track grouping for users, permissions, subscriptions, invitations, audit logs, and related administrative data.
- **Project**: A Toggl Track work category that may relate to clients, tasks, users, rates, and time entries.
- **Client**: A Toggl Track customer or business entity associated with projects and reporting.
- **Time Entry**: A tracked unit of work with time, duration, workspace, project, task, tag, and billing-related attributes.
- **Report or Export**: A summarized, filtered, or downloadable view of Toggl Track data.
- **MCP Capability**: A discoverable action exposed by the server with inputs, behavior, side-effect classification, and structured output.
- **Documentation Artifact**: User-facing or maintainer-facing guidance that explains setup, operation, examples, troubleshooting, and schema alignment.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A first-time user can configure the server in an MCP client, launch it through `uvx`, and complete a read-only Toggl Track verification workflow in 10 minutes or less using only the documentation.
- **SC-002**: 100% of non-deprecated operations in `swagger.json` are either exposed as discoverable MCP capabilities or listed in documentation with a specific unsupported rationale.
- **SC-003**: At least 95% of capability descriptions reviewed in a coverage audit include the capability purpose, required inputs, optional inputs, side-effect classification, and expected output summary.
- **SC-004**: Representative workflows for identity lookup, workspace listing, project management, time entry creation/update, report retrieval, and error handling can each be completed successfully in a test account.
- **SC-005**: 100% of documented examples use safe placeholder values and contain no real-looking tokens, private workspace IDs, or personal account data.
- **SC-006**: A reviewer unfamiliar with the repository can locate installation, configuration, security, troubleshooting, testing, and schema-update guidance within 2 minutes of opening the documentation.
- **SC-007**: Invalid credential, missing required input, permission denied, rate limit, and missing resource cases all produce actionable error responses that do not reveal credential values.

## Assumptions

- The repository's `swagger.json` describes Toggl API v9 and is the authoritative API reference for this feature.
- The target runtime is local or user-controlled MCP execution; the server does not provide a hosted multi-tenant service.
- Users already have a Toggl Track account and are responsible for obtaining a valid Toggl API credential.
- The first implementation should cover documented, non-deprecated operations by default; exclusions are acceptable only when explicitly documented with rationale.
- Credentials are supplied through the user's local environment or MCP client configuration and are not persisted by the server beyond what is needed to complete a request.
- "Ideal documentation" means production-ready documentation for both end users and maintainers, including verified commands, examples, security guidance, and schema coverage notes.
