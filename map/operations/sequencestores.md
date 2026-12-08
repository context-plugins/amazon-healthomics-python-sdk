<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sequencestores — operations

Accessor: `client.sequencestores` · Source: `amazon_healthomics/apis/sequencestores.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sequencestores.create_sequence_store2

- **Route**: `POST /sequencestore`
- **Auth**: `sigv4`
- **Signature**: `def create_sequence_store2(*, body: SequencestoreRequest | SequencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSequenceStoreResponse`
- **Returns (raw)**: `ApiResult[CreateSequenceStoreResponse, CreateSequenceStore2ErrorBody]`
- **Error**: `CreateSequenceStore2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreRequest` | `amazon_healthomics/models/sequencestore_request.py` |
| `SequencestoreRequestDict` | `amazon_healthomics/models/sequencestore_request.py` |
| `CreateSequenceStoreResponse` | `amazon_healthomics/models/create_sequence_store_response.py` |
| `CreateSequenceStore2ErrorBody` | `amazon_healthomics/errors/create_sequence_store2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestores.delete_sequence_store2

- **Route**: `DELETE /sequencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_sequence_store2(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSequenceStore2ErrorBody]`
- **Error**: `DeleteSequenceStore2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSequenceStore2ErrorBody` | `amazon_healthomics/errors/delete_sequence_store2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestores.get_sequence_store2

- **Route**: `GET /sequencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_sequence_store2(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetSequenceStoreResponse`
- **Returns (raw)**: `ApiResult[GetSequenceStoreResponse, GetSequenceStore2ErrorBody]`
- **Error**: `GetSequenceStore2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSequenceStoreResponse` | `amazon_healthomics/models/get_sequence_store_response.py` |
| `GetSequenceStore2ErrorBody` | `amazon_healthomics/errors/get_sequence_store2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestores.list_sequence_stores

- **Route**: `POST /sequencestores`
- **Auth**: `sigv4`
- **Signature**: `def list_sequence_stores(*, max_results: int | None = None, next_token: str | None = None, body: SequencestoresRequest | SequencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListSequenceStoresResponse`
- **Returns (raw)**: `ApiResult[ListSequenceStoresResponse, ListSequenceStoresErrorBody]`
- **Error**: `ListSequenceStoresErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoresRequest` | `amazon_healthomics/models/sequencestores_request.py` |
| `SequencestoresRequestDict` | `amazon_healthomics/models/sequencestores_request.py` |
| `ListSequenceStoresResponse` | `amazon_healthomics/models/list_sequence_stores_response.py` |
| `ListSequenceStoresErrorBody` | `amazon_healthomics/errors/list_sequence_stores_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestores.update_sequence_store

- **Route**: `PATCH /sequencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def update_sequence_store(id_: str, *, body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateSequenceStoreResponse`
- **Returns (raw)**: `ApiResult[UpdateSequenceStoreResponse, UpdateSequenceStoreErrorBody]`
- **Error**: `UpdateSequenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreRequestUpdateSequenceStore` | `amazon_healthomics/models/sequencestore_request_update_sequence_store.py` |
| `SequencestoreRequestUpdateSequenceStoreDict` | `amazon_healthomics/models/sequencestore_request_update_sequence_store.py` |
| `UpdateSequenceStoreResponse` | `amazon_healthomics/models/update_sequence_store_response.py` |
| `UpdateSequenceStoreErrorBody` | `amazon_healthomics/errors/update_sequence_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

