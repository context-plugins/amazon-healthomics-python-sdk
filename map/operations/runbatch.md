<!-- Generated file — do not edit; regenerated with the SDK. -->

# Runbatch — operations

Accessor: `client.runbatch` · Source: `amazon_healthomics/apis/runbatch.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.runbatch.cancel_run_batch

- **Route**: `POST /runBatch/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_run_batch(*, body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelRunBatchErrorBody]`
- **Error**: `CancelRunBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunBatchCancelRequest` | `amazon_healthomics/models/run_batch_cancel_request.py` |
| `RunBatchCancelRequestDict` | `amazon_healthomics/models/run_batch_cancel_request.py` |
| `CancelRunBatchErrorBody` | `amazon_healthomics/errors/cancel_run_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runbatch.delete_batch

- **Route**: `DELETE /runBatch/{batchId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_batch(batch_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_id`
- **Params**: `batch_id` — path `batchId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteBatchErrorBody]`
- **Error**: `DeleteBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBatchErrorBody` | `amazon_healthomics/errors/delete_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runbatch.delete_run_batch

- **Route**: `POST /runBatch/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_run_batch(*, body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRunBatchErrorBody]`
- **Error**: `DeleteRunBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunBatchDeleteRequest` | `amazon_healthomics/models/run_batch_delete_request.py` |
| `RunBatchDeleteRequestDict` | `amazon_healthomics/models/run_batch_delete_request.py` |
| `DeleteRunBatchErrorBody` | `amazon_healthomics/errors/delete_run_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runbatch.get_batch

- **Route**: `GET /runBatch/{batchId}`
- **Auth**: `sigv4`
- **Signature**: `def get_batch(batch_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_id`
- **Params**: `batch_id` — path `batchId`
- **Returns (parsed)**: `GetBatchResponse`
- **Returns (raw)**: `ApiResult[GetBatchResponse, GetBatchErrorBody]`
- **Error**: `GetBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBatchResponse` | `amazon_healthomics/models/get_batch_response.py` |
| `GetBatchErrorBody` | `amazon_healthomics/errors/get_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runbatch.list_batch

- **Route**: `GET /runBatch`
- **Auth**: `sigv4`
- **Signature**: `def list_batch(*, max_items: int | None = None, starting_token: str | None = None, status: str | None = None, name: str | None = None, run_group_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_items` — query `maxItems` · `starting_token` — query `startingToken` · `status` — query · `name` — query · `run_group_id` — query `runGroupId`
- **Returns (parsed)**: `ListBatchResponse`
- **Returns (raw)**: `ApiResult[ListBatchResponse, ListBatchErrorBody]`
- **Error**: `ListBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBatchResponse` | `amazon_healthomics/models/list_batch_response.py` |
| `ListBatchErrorBody` | `amazon_healthomics/errors/list_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runbatch.start_run_batch

- **Route**: `POST /runBatch`
- **Auth**: `sigv4`
- **Signature**: `def start_run_batch(*, body: RunBatchRequest | RunBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartRunBatchResponse`
- **Returns (raw)**: `ApiResult[StartRunBatchResponse, StartRunBatchErrorBody]`
- **Error**: `StartRunBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunBatchRequest` | `amazon_healthomics/models/run_batch_request.py` |
| `RunBatchRequestDict` | `amazon_healthomics/models/run_batch_request.py` |
| `StartRunBatchResponse` | `amazon_healthomics/models/start_run_batch_response.py` |
| `StartRunBatchErrorBody` | `amazon_healthomics/errors/start_run_batch_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

