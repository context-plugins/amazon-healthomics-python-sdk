<!-- Generated file — do not edit; regenerated with the SDK. -->

# Version — operations

Accessor: `client.version` · Source: `amazon_healthomics/apis/version.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.version.create_annotation_store_version

- **Route**: `POST /annotationStore/{name}/version`
- **Auth**: `sigv4`
- **Signature**: `def create_annotation_store_version(name: str, *, body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `CreateAnnotationStoreVersionResponse`
- **Returns (raw)**: `ApiResult[CreateAnnotationStoreVersionResponse, CreateAnnotationStoreVersionErrorBody]`
- **Error**: `CreateAnnotationStoreVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionRequest` | `amazon_healthomics/models/annotation_store_version_request.py` |
| `AnnotationStoreVersionRequestDict` | `amazon_healthomics/models/annotation_store_version_request.py` |
| `CreateAnnotationStoreVersionResponse` | `amazon_healthomics/models/create_annotation_store_version_response.py` |
| `CreateAnnotationStoreVersionErrorBody` | `amazon_healthomics/errors/create_annotation_store_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.create_workflow_version

- **Route**: `POST /workflow/{workflowId}/version`
- **Auth**: `sigv4`
- **Signature**: `def create_workflow_version(workflow_id: str, *, body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`
- **Params**: `workflow_id` — path `workflowId` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkflowVersionResponse`
- **Returns (raw)**: `ApiResult[CreateWorkflowVersionResponse, CreateWorkflowVersionErrorBody]`
- **Error**: `CreateWorkflowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowVersionRequest` | `amazon_healthomics/models/workflow_version_request.py` |
| `WorkflowVersionRequestDict` | `amazon_healthomics/models/workflow_version_request.py` |
| `CreateWorkflowVersionResponse` | `amazon_healthomics/models/create_workflow_version_response.py` |
| `CreateWorkflowVersionErrorBody` | `amazon_healthomics/errors/create_workflow_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.delete_annotation_store_versions2

- **Route**: `POST /annotationStore/{name}/versions/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_annotation_store_versions2(name: str, *, force: str | None = None, body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `force` — query · `body` — JSON body
- **Returns (parsed)**: `DeleteAnnotationStoreVersionsResponse`
- **Returns (raw)**: `ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersions2ErrorBody]`
- **Error**: `DeleteAnnotationStoreVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionsDeleteRequest` | `amazon_healthomics/models/annotation_store_versions_delete_request.py` |
| `AnnotationStoreVersionsDeleteRequestDict` | `amazon_healthomics/models/annotation_store_versions_delete_request.py` |
| `DeleteAnnotationStoreVersionsResponse` | `amazon_healthomics/models/delete_annotation_store_versions_response.py` |
| `DeleteAnnotationStoreVersions2ErrorBody` | `amazon_healthomics/errors/delete_annotation_store_versions2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.delete_workflow_version

- **Route**: `DELETE /workflow/{workflowId}/version/{versionName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_workflow_version(workflow_id: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`, `version_name`
- **Params**: `workflow_id` — path `workflowId` · `version_name` — path `versionName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteWorkflowVersionErrorBody]`
- **Error**: `DeleteWorkflowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkflowVersionErrorBody` | `amazon_healthomics/errors/delete_workflow_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.get_annotation_store_version

- **Route**: `GET /annotationStore/{name}/version/{versionName}`
- **Auth**: `sigv4`
- **Signature**: `def get_annotation_store_version(name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `version_name`
- **Params**: `name` — path · `version_name` — path `versionName`
- **Returns (parsed)**: `GetAnnotationStoreVersionResponse`
- **Returns (raw)**: `ApiResult[GetAnnotationStoreVersionResponse, GetAnnotationStoreVersionErrorBody]`
- **Error**: `GetAnnotationStoreVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnnotationStoreVersionResponse` | `amazon_healthomics/models/get_annotation_store_version_response.py` |
| `GetAnnotationStoreVersionErrorBody` | `amazon_healthomics/errors/get_annotation_store_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.get_workflow_version

- **Route**: `GET /workflow/{workflowId}/version/{versionName}`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow_version(workflow_id: str, version_name: str, *, type_: str | None = None, export: list[str] | None = None, workflow_owner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`, `version_name`
- **Params**: `workflow_id` — path `workflowId` · `version_name` — path `versionName` · `type_` — query `type` · `export` — query · `workflow_owner_id` — query `workflowOwnerId`
- **Returns (parsed)**: `GetWorkflowVersionResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowVersionResponse, GetWorkflowVersionErrorBody]`
- **Error**: `GetWorkflowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowVersionResponse` | `amazon_healthomics/models/get_workflow_version_response.py` |
| `GetWorkflowVersionErrorBody` | `amazon_healthomics/errors/get_workflow_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.list_annotation_store_versions2

- **Route**: `POST /annotationStore/{name}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_annotation_store_versions2(name: str, *, max_results: int | None = None, next_token: str | None = None, body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListAnnotationStoreVersionsResponse`
- **Returns (raw)**: `ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersions2ErrorBody]`
- **Error**: `ListAnnotationStoreVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionsRequest` | `amazon_healthomics/models/annotation_store_versions_request.py` |
| `AnnotationStoreVersionsRequestDict` | `amazon_healthomics/models/annotation_store_versions_request.py` |
| `ListAnnotationStoreVersionsResponse` | `amazon_healthomics/models/list_annotation_store_versions_response.py` |
| `ListAnnotationStoreVersions2ErrorBody` | `amazon_healthomics/errors/list_annotation_store_versions2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.list_workflow_versions

- **Route**: `GET /workflow/{workflowId}/version`
- **Auth**: `sigv4`
- **Signature**: `def list_workflow_versions(workflow_id: str, *, type_: str | None = None, workflow_owner_id: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`
- **Params**: `workflow_id` — path `workflowId` · `type_` — query `type` · `workflow_owner_id` — query `workflowOwnerId` · `starting_token` — query `startingToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWorkflowVersionsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowVersionsResponse, ListWorkflowVersionsErrorBody]`
- **Error**: `ListWorkflowVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkflowVersionsResponse` | `amazon_healthomics/models/list_workflow_versions_response.py` |
| `ListWorkflowVersionsErrorBody` | `amazon_healthomics/errors/list_workflow_versions_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.update_annotation_store_version

- **Route**: `POST /annotationStore/{name}/version/{versionName}`
- **Auth**: `sigv4`
- **Signature**: `def update_annotation_store_version(name: str, version_name: str, *, body: AnnotationStoreVersionRequestUpdateAnnotationStoreVersion | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `version_name`
- **Params**: `name` — path · `version_name` — path `versionName` · `body` — JSON body
- **Returns (parsed)**: `UpdateAnnotationStoreVersionResponse`
- **Returns (raw)**: `ApiResult[UpdateAnnotationStoreVersionResponse, UpdateAnnotationStoreVersionErrorBody]`
- **Error**: `UpdateAnnotationStoreVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionRequestUpdateAnnotationStoreVersion` | `amazon_healthomics/models/annotation_store_version_request_update_annotation_store_version.py` |
| `AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict` | `amazon_healthomics/models/annotation_store_version_request_update_annotation_store_version.py` |
| `UpdateAnnotationStoreVersionResponse` | `amazon_healthomics/models/update_annotation_store_version_response.py` |
| `UpdateAnnotationStoreVersionErrorBody` | `amazon_healthomics/errors/update_annotation_store_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.version.update_workflow_version

- **Route**: `POST /workflow/{workflowId}/version/{versionName}`
- **Auth**: `sigv4`
- **Signature**: `def update_workflow_version(workflow_id: str, version_name: str, *, body: WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`, `version_name`
- **Params**: `workflow_id` — path `workflowId` · `version_name` — path `versionName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateWorkflowVersionErrorBody]`
- **Error**: `UpdateWorkflowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowVersionRequestUpdateWorkflowVersion` | `amazon_healthomics/models/workflow_version_request_update_workflow_version.py` |
| `WorkflowVersionRequestUpdateWorkflowVersionDict` | `amazon_healthomics/models/workflow_version_request_update_workflow_version.py` |
| `UpdateWorkflowVersionErrorBody` | `amazon_healthomics/errors/update_workflow_version_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

