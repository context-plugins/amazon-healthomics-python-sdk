<!-- Generated file — do not edit; regenerated with the SDK. -->

# Referencestore — operations

Accessor: `client.referencestore` · Source: `amazon_healthomics/apis/referencestore.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.referencestore.create_reference_store

- **Route**: `POST /referencestore`
- **Auth**: `sigv4`
- **Signature**: `def create_reference_store(*, body: ReferencestoreRequest | ReferencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateReferenceStoreResponse`
- **Returns (raw)**: `ApiResult[CreateReferenceStoreResponse, CreateReferenceStoreErrorBody]`
- **Error**: `CreateReferenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoreRequest` | `amazon_healthomics/models/referencestore_request.py` |
| `ReferencestoreRequestDict` | `amazon_healthomics/models/referencestore_request.py` |
| `CreateReferenceStoreResponse` | `amazon_healthomics/models/create_reference_store_response.py` |
| `CreateReferenceStoreErrorBody` | `amazon_healthomics/errors/create_reference_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.delete_reference

- **Route**: `DELETE /referencestore/{referenceStoreId}/reference/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_reference(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `reference_store_id`
- **Params**: `id_` — path `id` · `reference_store_id` — path `referenceStoreId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteReferenceErrorBody]`
- **Error**: `DeleteReferenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteReferenceErrorBody` | `amazon_healthomics/errors/delete_reference_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.delete_reference_store

- **Route**: `DELETE /referencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_reference_store(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteReferenceStoreErrorBody]`
- **Error**: `DeleteReferenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteReferenceStoreErrorBody` | `amazon_healthomics/errors/delete_reference_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.get_reference

- **Route**: `GET /referencestore/{referenceStoreId}/reference/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_reference(id_: str, reference_store_id: str, part_number: int, *, file: str | None = None, range_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `reference_store_id`, `part_number`
- **Params**: `id_` — path `id` · `reference_store_id` — path `referenceStoreId` · `part_number` — query `partNumber` · `file` — query · `range_` — header `Range`
- **Returns (parsed)**: `GetReferenceResponse`
- **Returns (raw)**: `ApiResult[GetReferenceResponse, GetReferenceErrorBody]`
- **Error**: `GetReferenceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `RangeNotSatisfiableException` [416] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReferenceResponse` | `amazon_healthomics/models/get_reference_response.py` |
| `GetReferenceErrorBody` | `amazon_healthomics/errors/get_reference_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `RangeNotSatisfiableException` | `amazon_healthomics/models/range_not_satisfiable_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.get_reference_import_job

- **Route**: `GET /referencestore/{referenceStoreId}/importjob/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_reference_import_job(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `reference_store_id`
- **Params**: `id_` — path `id` · `reference_store_id` — path `referenceStoreId`
- **Returns (parsed)**: `GetReferenceImportJobResponse`
- **Returns (raw)**: `ApiResult[GetReferenceImportJobResponse, GetReferenceImportJobErrorBody]`
- **Error**: `GetReferenceImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReferenceImportJobResponse` | `amazon_healthomics/models/get_reference_import_job_response.py` |
| `GetReferenceImportJobErrorBody` | `amazon_healthomics/errors/get_reference_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.get_reference_metadata

- **Route**: `GET /referencestore/{referenceStoreId}/reference/{id}/metadata`
- **Auth**: `sigv4`
- **Signature**: `def get_reference_metadata(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `reference_store_id`
- **Params**: `id_` — path `id` · `reference_store_id` — path `referenceStoreId`
- **Returns (parsed)**: `GetReferenceMetadataResponse`
- **Returns (raw)**: `ApiResult[GetReferenceMetadataResponse, GetReferenceMetadataErrorBody]`
- **Error**: `GetReferenceMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReferenceMetadataResponse` | `amazon_healthomics/models/get_reference_metadata_response.py` |
| `GetReferenceMetadataErrorBody` | `amazon_healthomics/errors/get_reference_metadata_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.get_reference_store

- **Route**: `GET /referencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_reference_store(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetReferenceStoreResponse`
- **Returns (raw)**: `ApiResult[GetReferenceStoreResponse, GetReferenceStoreErrorBody]`
- **Error**: `GetReferenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReferenceStoreResponse` | `amazon_healthomics/models/get_reference_store_response.py` |
| `GetReferenceStoreErrorBody` | `amazon_healthomics/errors/get_reference_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.list_reference_import_jobs

- **Route**: `POST /referencestore/{referenceStoreId}/importjobs`
- **Auth**: `sigv4`
- **Signature**: `def list_reference_import_jobs(reference_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `reference_store_id`
- **Params**: `reference_store_id` — path `referenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReferenceImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListReferenceImportJobsResponse, ListReferenceImportJobsErrorBody]`
- **Error**: `ListReferenceImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoreImportjobsRequest` | `amazon_healthomics/models/referencestore_importjobs_request.py` |
| `ReferencestoreImportjobsRequestDict` | `amazon_healthomics/models/referencestore_importjobs_request.py` |
| `ListReferenceImportJobsResponse` | `amazon_healthomics/models/list_reference_import_jobs_response.py` |
| `ListReferenceImportJobsErrorBody` | `amazon_healthomics/errors/list_reference_import_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.list_reference_stores

- **Route**: `POST /referencestores`
- **Auth**: `sigv4`
- **Signature**: `def list_reference_stores(*, max_results: int | None = None, next_token: str | None = None, body: ReferencestoresRequest | ReferencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReferenceStoresResponse`
- **Returns (raw)**: `ApiResult[ListReferenceStoresResponse, ListReferenceStoresErrorBody]`
- **Error**: `ListReferenceStoresErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoresRequest` | `amazon_healthomics/models/referencestores_request.py` |
| `ReferencestoresRequestDict` | `amazon_healthomics/models/referencestores_request.py` |
| `ListReferenceStoresResponse` | `amazon_healthomics/models/list_reference_stores_response.py` |
| `ListReferenceStoresErrorBody` | `amazon_healthomics/errors/list_reference_stores_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.list_references

- **Route**: `POST /referencestore/{referenceStoreId}/references`
- **Auth**: `sigv4`
- **Signature**: `def list_references(reference_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `reference_store_id`
- **Params**: `reference_store_id` — path `referenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReferencesResponse`
- **Returns (raw)**: `ApiResult[ListReferencesResponse, ListReferencesErrorBody]`
- **Error**: `ListReferencesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoreReferencesRequest` | `amazon_healthomics/models/referencestore_references_request.py` |
| `ReferencestoreReferencesRequestDict` | `amazon_healthomics/models/referencestore_references_request.py` |
| `ListReferencesResponse` | `amazon_healthomics/models/list_references_response.py` |
| `ListReferencesErrorBody` | `amazon_healthomics/errors/list_references_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.referencestore.start_reference_import_job

- **Route**: `POST /referencestore/{referenceStoreId}/importjob`
- **Auth**: `sigv4`
- **Signature**: `def start_reference_import_job(reference_store_id: str, *, body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `reference_store_id`
- **Params**: `reference_store_id` — path `referenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `StartReferenceImportJobResponse`
- **Returns (raw)**: `ApiResult[StartReferenceImportJobResponse, StartReferenceImportJobErrorBody]`
- **Error**: `StartReferenceImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoreImportjobRequest` | `amazon_healthomics/models/referencestore_importjob_request.py` |
| `ReferencestoreImportjobRequestDict` | `amazon_healthomics/models/referencestore_importjob_request.py` |
| `StartReferenceImportJobResponse` | `amazon_healthomics/models/start_reference_import_job_response.py` |
| `StartReferenceImportJobErrorBody` | `amazon_healthomics/errors/start_reference_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

