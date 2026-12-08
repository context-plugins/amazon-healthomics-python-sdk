<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_healthomics/apis/operations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.delete_annotation_store_versions

- **Route**: `POST /annotationStore/{name}/versions/delete`
- **Auth**: `sigv4`
- **Signature**: `def delete_annotation_store_versions(name: str, *, force: str | None = None, body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `force` — query · `body` — JSON body
- **Returns (parsed)**: `DeleteAnnotationStoreVersionsResponse`
- **Returns (raw)**: `ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersionsErrorBody]`
- **Error**: `DeleteAnnotationStoreVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionsDeleteRequest` | `amazon_healthomics/models/annotation_store_versions_delete_request.py` |
| `AnnotationStoreVersionsDeleteRequestDict` | `amazon_healthomics/models/annotation_store_versions_delete_request.py` |
| `DeleteAnnotationStoreVersionsResponse` | `amazon_healthomics/models/delete_annotation_store_versions_response.py` |
| `DeleteAnnotationStoreVersionsErrorBody` | `amazon_healthomics/errors/delete_annotation_store_versions_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.operations.list_annotation_store_versions

- **Route**: `POST /annotationStore/{name}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_annotation_store_versions(name: str, *, max_results: int | None = None, next_token: str | None = None, body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListAnnotationStoreVersionsResponse`
- **Returns (raw)**: `ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersionsErrorBody]`
- **Error**: `ListAnnotationStoreVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnnotationStoreVersionsRequest` | `amazon_healthomics/models/annotation_store_versions_request.py` |
| `AnnotationStoreVersionsRequestDict` | `amazon_healthomics/models/annotation_store_versions_request.py` |
| `ListAnnotationStoreVersionsResponse` | `amazon_healthomics/models/list_annotation_store_versions_response.py` |
| `ListAnnotationStoreVersionsErrorBody` | `amazon_healthomics/errors/list_annotation_store_versions_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.operations.list_shares

- **Route**: `POST /shares`
- **Auth**: `sigv4`
- **Signature**: `def list_shares(*, next_token: str | None = None, max_results: int | None = None, body: SharesRequest | SharesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListSharesResponse`
- **Returns (raw)**: `ApiResult[ListSharesResponse, ListSharesErrorBody]`
- **Error**: `ListSharesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SharesRequest` | `amazon_healthomics/models/shares_request.py` |
| `SharesRequestDict` | `amazon_healthomics/models/shares_request.py` |
| `ListSharesResponse` | `amazon_healthomics/models/list_shares_response.py` |
| `ListSharesErrorBody` | `amazon_healthomics/errors/list_shares_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

