<!-- Generated file — do not edit; regenerated with the SDK. -->

# RunGroup — operations

Accessor: `client.run_group` · Source: `amazon_healthomics/apis/run_group.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.run_group.create_run_group

- **Route**: `POST /runGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_run_group(*, body: RunGroupRequest | RunGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRunGroupResponse`
- **Returns (raw)**: `ApiResult[CreateRunGroupResponse, CreateRunGroupErrorBody]`
- **Error**: `CreateRunGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunGroupRequest` | `amazon_healthomics/models/run_group_request.py` |
| `RunGroupRequestDict` | `amazon_healthomics/models/run_group_request.py` |
| `CreateRunGroupResponse` | `amazon_healthomics/models/create_run_group_response.py` |
| `CreateRunGroupErrorBody` | `amazon_healthomics/errors/create_run_group_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run_group.delete_run_group

- **Route**: `DELETE /runGroup/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_run_group(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRunGroupErrorBody]`
- **Error**: `DeleteRunGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRunGroupErrorBody` | `amazon_healthomics/errors/delete_run_group_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run_group.get_run_group

- **Route**: `GET /runGroup/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_run_group(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetRunGroupResponse`
- **Returns (raw)**: `ApiResult[GetRunGroupResponse, GetRunGroupErrorBody]`
- **Error**: `GetRunGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRunGroupResponse` | `amazon_healthomics/models/get_run_group_response.py` |
| `GetRunGroupErrorBody` | `amazon_healthomics/errors/get_run_group_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run_group.list_run_groups

- **Route**: `GET /runGroup`
- **Auth**: `sigv4`
- **Signature**: `def list_run_groups(*, name: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name` — query · `starting_token` — query `startingToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRunGroupsResponse`
- **Returns (raw)**: `ApiResult[ListRunGroupsResponse, ListRunGroupsErrorBody]`
- **Error**: `ListRunGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRunGroupsResponse` | `amazon_healthomics/models/list_run_groups_response.py` |
| `ListRunGroupsErrorBody` | `amazon_healthomics/errors/list_run_groups_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run_group.update_run_group

- **Route**: `POST /runGroup/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_run_group(id_: str, *, body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRunGroupErrorBody]`
- **Error**: `UpdateRunGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunGroupRequestUpdateRunGroup` | `amazon_healthomics/models/run_group_request_update_run_group.py` |
| `RunGroupRequestUpdateRunGroupDict` | `amazon_healthomics/models/run_group_request_update_run_group.py` |
| `UpdateRunGroupErrorBody` | `amazon_healthomics/errors/update_run_group_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

