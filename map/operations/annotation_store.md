<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnnotationStore — operations

Accessor: `client.annotation_store` · Source: `amazon_healthomics/apis/annotation_store.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.annotation_store.create_annotation_store

- **Route**: `POST /annotationStore`
- **Auth**: `sigv4`
- **Signature**: `def create_annotation_store(*, body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAnnotationStoreResponse`
- **Returns (raw)**: `ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStoreErrorBody]`
- **Error**: `CreateAnnotationStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreRequest` | `amazon_healthomics/models/annotation_store_request.py` |
| `AnnotationStoreRequestDict` | `amazon_healthomics/models/annotation_store_request.py` |
| `CreateAnnotationStoreResponse` | `amazon_healthomics/models/create_annotation_store_response.py` |
| `CreateAnnotationStoreErrorBody` | `amazon_healthomics/errors/create_annotation_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.annotation_store.delete_annotation_store

- **Route**: `DELETE /annotationStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_annotation_store(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `force` — query
- **Returns (parsed)**: `DeleteAnnotationStoreResponse`
- **Returns (raw)**: `ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStoreErrorBody]`
- **Error**: `DeleteAnnotationStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnnotationStoreResponse` | `amazon_healthomics/models/delete_annotation_store_response.py` |
| `DeleteAnnotationStoreErrorBody` | `amazon_healthomics/errors/delete_annotation_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.annotation_store.get_annotation_store

- **Route**: `GET /annotationStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_annotation_store(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `GetAnnotationStoreResponse`
- **Returns (raw)**: `ApiResult[GetAnnotationStoreResponse, GetAnnotationStoreErrorBody]`
- **Error**: `GetAnnotationStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnnotationStoreResponse` | `amazon_healthomics/models/get_annotation_store_response.py` |
| `GetAnnotationStoreErrorBody` | `amazon_healthomics/errors/get_annotation_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.annotation_store.update_annotation_store

- **Route**: `POST /annotationStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def update_annotation_store(name: str, *, body: AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateAnnotationStoreResponse`
- **Returns (raw)**: `ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStoreErrorBody]`
- **Error**: `UpdateAnnotationStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreRequestUpdateAnnotationStore` | `amazon_healthomics/models/annotation_store_request_update_annotation_store.py` |
| `AnnotationStoreRequestUpdateAnnotationStoreDict` | `amazon_healthomics/models/annotation_store_request_update_annotation_store.py` |
| `UpdateAnnotationStoreResponse` | `amazon_healthomics/models/update_annotation_store_response.py` |
| `UpdateAnnotationStoreErrorBody` | `amazon_healthomics/errors/update_annotation_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

