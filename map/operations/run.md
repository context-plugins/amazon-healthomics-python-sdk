<!-- Generated file — do not edit; regenerated with the SDK. -->

# Run — operations

Accessor: `client.run` · Source: `amazon_healthomics/apis/run.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.run.cancel_run

- **Route**: `POST /run/{id}/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_run(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CancelRunErrorBody]`
- **Error**: `CancelRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelRunErrorBody` | `amazon_healthomics/errors/cancel_run_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.delete_run

- **Route**: `DELETE /run/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_run(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRunErrorBody]`
- **Error**: `DeleteRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRunErrorBody` | `amazon_healthomics/errors/delete_run_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.get_run

- **Route**: `GET /run/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_run(id_: str, *, export: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `export` — query
- **Returns (parsed)**: `GetRunResponse`
- **Returns (raw)**: `ApiResult[GetRunResponse, GetRunErrorBody]`
- **Error**: `GetRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRunResponse` | `amazon_healthomics/models/get_run_response.py` |
| `GetRunErrorBody` | `amazon_healthomics/errors/get_run_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.get_run_task

- **Route**: `GET /run/{id}/task/{taskId}`
- **Auth**: `sigv4`
- **Signature**: `def get_run_task(id_: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `task_id`
- **Params**: `id_` — path `id` · `task_id` — path `taskId`
- **Returns (parsed)**: `GetRunTaskResponse`
- **Returns (raw)**: `ApiResult[GetRunTaskResponse, GetRunTaskErrorBody]`
- **Error**: `GetRunTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRunTaskResponse` | `amazon_healthomics/models/get_run_task_response.py` |
| `GetRunTaskErrorBody` | `amazon_healthomics/errors/get_run_task_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.list_run_tasks

- **Route**: `GET /run/{id}/task`
- **Auth**: `sigv4`
- **Signature**: `def list_run_tasks(id_: str, *, status: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `status` — query · `starting_token` — query `startingToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRunTasksResponse`
- **Returns (raw)**: `ApiResult[ListRunTasksResponse, ListRunTasksErrorBody]`
- **Error**: `ListRunTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRunTasksResponse` | `amazon_healthomics/models/list_run_tasks_response.py` |
| `ListRunTasksErrorBody` | `amazon_healthomics/errors/list_run_tasks_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.list_runs

- **Route**: `GET /run`
- **Auth**: `sigv4`
- **Signature**: `def list_runs(*, name: str | None = None, run_group_id: str | None = None, batch_id: str | None = None, starting_token: str | None = None, max_results: int | None = None, status: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name` — query · `run_group_id` — query `runGroupId` · `batch_id` — query `batchId` · `starting_token` — query `startingToken` · `max_results` — query `maxResults` · `status` — query
- **Returns (parsed)**: `ListRunsResponse`
- **Returns (raw)**: `ApiResult[ListRunsResponse, ListRunsErrorBody]`
- **Error**: `ListRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRunsResponse` | `amazon_healthomics/models/list_runs_response.py` |
| `ListRunsErrorBody` | `amazon_healthomics/errors/list_runs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.list_runs_in_batch

- **Route**: `GET /runBatch/{batchId}/run`
- **Auth**: `sigv4`
- **Signature**: `def list_runs_in_batch(batch_id: str, *, max_items: int | None = None, starting_token: str | None = None, submission_status: str | None = None, run_setting_id: str | None = None, run_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_id`
- **Params**: `batch_id` — path `batchId` · `max_items` — query `maxItems` · `starting_token` — query `startingToken` · `submission_status` — query `submissionStatus` · `run_setting_id` — query `runSettingId` · `run_id` — query `runId`
- **Returns (parsed)**: `ListRunsInBatchResponse`
- **Returns (raw)**: `ApiResult[ListRunsInBatchResponse, ListRunsInBatchErrorBody]`
- **Error**: `ListRunsInBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRunsInBatchResponse` | `amazon_healthomics/models/list_runs_in_batch_response.py` |
| `ListRunsInBatchErrorBody` | `amazon_healthomics/errors/list_runs_in_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.run.start_run

- **Route**: `POST /run`
- **Auth**: `sigv4`
- **Signature**: `def start_run(*, body: RunRequest | RunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartRunResponse`
- **Returns (raw)**: `ApiResult[StartRunResponse, StartRunErrorBody]`
- **Error**: `StartRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunRequest` | `amazon_healthomics/models/run_request.py` |
| `RunRequestDict` | `amazon_healthomics/models/run_request.py` |
| `StartRunResponse` | `amazon_healthomics/models/start_run_response.py` |
| `StartRunErrorBody` | `amazon_healthomics/errors/start_run_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

