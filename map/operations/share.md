<!-- Generated file — do not edit; regenerated with the SDK. -->

# Share — operations

Accessor: `client.share` · Source: `amazon_healthomics/apis/share.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.share.accept_share

- **Route**: `POST /share/{shareId}`
- **Auth**: `sigv4`
- **Signature**: `def accept_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `share_id`
- **Params**: `share_id` — path `shareId`
- **Returns (parsed)**: `AcceptShareResponse`
- **Returns (raw)**: `ApiResult[AcceptShareResponse, AcceptShareErrorBody]`
- **Error**: `AcceptShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AcceptShareResponse` | `amazon_healthomics/models/accept_share_response.py` |
| `AcceptShareErrorBody` | `amazon_healthomics/errors/accept_share_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.share.create_share

- **Route**: `POST /share`
- **Auth**: `sigv4`
- **Signature**: `def create_share(*, body: ShareRequest | ShareRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateShareResponse`
- **Returns (raw)**: `ApiResult[CreateShareResponse, CreateShareErrorBody]`
- **Error**: `CreateShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ShareRequest` | `amazon_healthomics/models/share_request.py` |
| `ShareRequestDict` | `amazon_healthomics/models/share_request.py` |
| `CreateShareResponse` | `amazon_healthomics/models/create_share_response.py` |
| `CreateShareErrorBody` | `amazon_healthomics/errors/create_share_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.share.delete_share

- **Route**: `DELETE /share/{shareId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `share_id`
- **Params**: `share_id` — path `shareId`
- **Returns (parsed)**: `DeleteShareResponse`
- **Returns (raw)**: `ApiResult[DeleteShareResponse, DeleteShareErrorBody]`
- **Error**: `DeleteShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteShareResponse` | `amazon_healthomics/models/delete_share_response.py` |
| `DeleteShareErrorBody` | `amazon_healthomics/errors/delete_share_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.share.get_share

- **Route**: `GET /share/{shareId}`
- **Auth**: `sigv4`
- **Signature**: `def get_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `share_id`
- **Params**: `share_id` — path `shareId`
- **Returns (parsed)**: `GetShareResponse`
- **Returns (raw)**: `ApiResult[GetShareResponse, GetShareErrorBody]`
- **Error**: `GetShareErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetShareResponse` | `amazon_healthomics/models/get_share_response.py` |
| `GetShareErrorBody` | `amazon_healthomics/errors/get_share_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.share.list_shares2

- **Route**: `POST /shares`
- **Auth**: `sigv4`
- **Signature**: `def list_shares2(*, next_token: str | None = None, max_results: int | None = None, body: SharesRequest | SharesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListSharesResponse`
- **Returns (raw)**: `ApiResult[ListSharesResponse, ListShares2ErrorBody]`
- **Error**: `ListShares2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SharesRequest` | `amazon_healthomics/models/shares_request.py` |
| `SharesRequestDict` | `amazon_healthomics/models/shares_request.py` |
| `ListSharesResponse` | `amazon_healthomics/models/list_shares_response.py` |
| `ListShares2ErrorBody` | `amazon_healthomics/errors/list_shares2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

