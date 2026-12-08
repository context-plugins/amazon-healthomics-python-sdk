<!-- Generated file — do not edit; regenerated with the SDK. -->

# Runcache — operations

Accessor: `client.runcache` · Source: `amazon_healthomics/apis/runcache.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.runcache.create_run_cache

- **Route**: `POST /runCache`
- **Auth**: `sigv4`
- **Signature**: `def create_run_cache(*, body: RunCacheRequest | RunCacheRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRunCacheResponse`
- **Returns (raw)**: `ApiResult[CreateRunCacheResponse, CreateRunCacheErrorBody]`
- **Error**: `CreateRunCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunCacheRequest` | `amazon_healthomics/models/run_cache_request.py` |
| `RunCacheRequestDict` | `amazon_healthomics/models/run_cache_request.py` |
| `CreateRunCacheResponse` | `amazon_healthomics/models/create_run_cache_response.py` |
| `CreateRunCacheErrorBody` | `amazon_healthomics/errors/create_run_cache_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runcache.delete_run_cache

- **Route**: `DELETE /runCache/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_run_cache(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRunCacheErrorBody]`
- **Error**: `DeleteRunCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRunCacheErrorBody` | `amazon_healthomics/errors/delete_run_cache_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runcache.get_run_cache

- **Route**: `GET /runCache/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_run_cache(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetRunCacheResponse`
- **Returns (raw)**: `ApiResult[GetRunCacheResponse, GetRunCacheErrorBody]`
- **Error**: `GetRunCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRunCacheResponse` | `amazon_healthomics/models/get_run_cache_response.py` |
| `GetRunCacheErrorBody` | `amazon_healthomics/errors/get_run_cache_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runcache.list_run_caches

- **Route**: `GET /runCache`
- **Auth**: `sigv4`
- **Signature**: `def list_run_caches(*, max_results: int | None = None, starting_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `starting_token` — query `startingToken`
- **Returns (parsed)**: `ListRunCachesResponse`
- **Returns (raw)**: `ApiResult[ListRunCachesResponse, ListRunCachesErrorBody]`
- **Error**: `ListRunCachesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRunCachesResponse` | `amazon_healthomics/models/list_run_caches_response.py` |
| `ListRunCachesErrorBody` | `amazon_healthomics/errors/list_run_caches_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.runcache.update_run_cache

- **Route**: `POST /runCache/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_run_cache(id_: str, *, body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRunCacheErrorBody]`
- **Error**: `UpdateRunCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RunCacheRequestUpdateRunCache` | `amazon_healthomics/models/run_cache_request_update_run_cache.py` |
| `RunCacheRequestUpdateRunCacheDict` | `amazon_healthomics/models/run_cache_request_update_run_cache.py` |
| `UpdateRunCacheErrorBody` | `amazon_healthomics/errors/update_run_cache_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

