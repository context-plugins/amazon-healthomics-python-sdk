<!-- Generated file — do not edit; regenerated with the SDK. -->

# VariantStore — operations

Accessor: `client.variant_store` · Source: `amazon_healthomics/apis/variant_store.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.variant_store.create_variant_store

- **Route**: `POST /variantStore`
- **Auth**: `sigv4`
- **Signature**: `def create_variant_store(*, body: VariantStoreRequest | VariantStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVariantStoreResponse`
- **Returns (raw)**: `ApiResult[CreateVariantStoreResponse, CreateVariantStoreErrorBody]`
- **Error**: `CreateVariantStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VariantStoreRequest` | `amazon_healthomics/models/variant_store_request.py` |
| `VariantStoreRequestDict` | `amazon_healthomics/models/variant_store_request.py` |
| `CreateVariantStoreResponse` | `amazon_healthomics/models/create_variant_store_response.py` |
| `CreateVariantStoreErrorBody` | `amazon_healthomics/errors/create_variant_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.variant_store.delete_variant_store

- **Route**: `DELETE /variantStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_variant_store(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `force` — query
- **Returns (parsed)**: `DeleteVariantStoreResponse`
- **Returns (raw)**: `ApiResult[DeleteVariantStoreResponse, DeleteVariantStoreErrorBody]`
- **Error**: `DeleteVariantStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVariantStoreResponse` | `amazon_healthomics/models/delete_variant_store_response.py` |
| `DeleteVariantStoreErrorBody` | `amazon_healthomics/errors/delete_variant_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.variant_store.get_variant_store

- **Route**: `GET /variantStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def get_variant_store(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `GetVariantStoreResponse`
- **Returns (raw)**: `ApiResult[GetVariantStoreResponse, GetVariantStoreErrorBody]`
- **Error**: `GetVariantStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVariantStoreResponse` | `amazon_healthomics/models/get_variant_store_response.py` |
| `GetVariantStoreErrorBody` | `amazon_healthomics/errors/get_variant_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.variant_store.update_variant_store

- **Route**: `POST /variantStore/{name}`
- **Auth**: `sigv4`
- **Signature**: `def update_variant_store(name: str, *, body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateVariantStoreResponse`
- **Returns (raw)**: `ApiResult[UpdateVariantStoreResponse, UpdateVariantStoreErrorBody]`
- **Error**: `UpdateVariantStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VariantStoreRequestUpdateVariantStore` | `amazon_healthomics/models/variant_store_request_update_variant_store.py` |
| `VariantStoreRequestUpdateVariantStoreDict` | `amazon_healthomics/models/variant_store_request_update_variant_store.py` |
| `UpdateVariantStoreResponse` | `amazon_healthomics/models/update_variant_store_response.py` |
| `UpdateVariantStoreErrorBody` | `amazon_healthomics/errors/update_variant_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

