<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workflow — operations

Accessor: `client.workflow` · Source: `amazon_healthomics/apis/workflow.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workflow.create_workflow

- **Route**: `POST /workflow`
- **Auth**: `sigv4`
- **Signature**: `def create_workflow(*, body: WorkflowRequest | WorkflowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWorkflowResponse`
- **Returns (raw)**: `ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]`
- **Error**: `CreateWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowRequest` | `amazon_healthomics/models/workflow_request.py` |
| `WorkflowRequestDict` | `amazon_healthomics/models/workflow_request.py` |
| `CreateWorkflowResponse` | `amazon_healthomics/models/create_workflow_response.py` |
| `CreateWorkflowErrorBody` | `amazon_healthomics/errors/create_workflow_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.workflow.delete_workflow

- **Route**: `DELETE /workflow/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workflow(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteWorkflowErrorBody]`
- **Error**: `DeleteWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkflowErrorBody` | `amazon_healthomics/errors/delete_workflow_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.workflow.get_workflow

- **Route**: `GET /workflow/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow(id_: str, *, type_: str | None = None, export: list[str] | None = None, workflow_owner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `type_` — query `type` · `export` — query · `workflow_owner_id` — query `workflowOwnerId`
- **Returns (parsed)**: `GetWorkflowResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]`
- **Error**: `GetWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowResponse` | `amazon_healthomics/models/get_workflow_response.py` |
| `GetWorkflowErrorBody` | `amazon_healthomics/errors/get_workflow_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.workflow.list_workflows

- **Route**: `GET /workflow`
- **Auth**: `sigv4`
- **Signature**: `def list_workflows(*, type_: str | None = None, name: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type` · `name` — query · `starting_token` — query `startingToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWorkflowsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]`
- **Error**: `ListWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkflowsResponse` | `amazon_healthomics/models/list_workflows_response.py` |
| `ListWorkflowsErrorBody` | `amazon_healthomics/errors/list_workflows_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.workflow.update_workflow

- **Route**: `POST /workflow/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_workflow(id_: str, *, body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateWorkflowErrorBody]`
- **Error**: `UpdateWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowRequestUpdateWorkflow` | `amazon_healthomics/models/workflow_request_update_workflow.py` |
| `WorkflowRequestUpdateWorkflowDict` | `amazon_healthomics/models/workflow_request_update_workflow.py` |
| `UpdateWorkflowErrorBody` | `amazon_healthomics/errors/update_workflow_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

