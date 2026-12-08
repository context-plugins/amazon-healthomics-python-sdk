<!-- Generated file — do not edit; regenerated with the SDK. -->

# Referencestores — operations

Accessor: `client.referencestores` · Source: `amazon_healthomics/apis/referencestores.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.referencestores.list_reference_stores2

- **Route**: `POST /referencestores`
- **Auth**: `sigv4`
- **Signature**: `def list_reference_stores2(*, max_results: int | None = None, next_token: str | None = None, body: ReferencestoresRequest | ReferencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReferenceStoresResponse`
- **Returns (raw)**: `ApiResult[ListReferenceStoresResponse, ListReferenceStores2ErrorBody]`
- **Error**: `ListReferenceStores2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferencestoresRequest` | `amazon_healthomics/models/referencestores_request.py` |
| `ReferencestoresRequestDict` | `amazon_healthomics/models/referencestores_request.py` |
| `ListReferenceStoresResponse` | `amazon_healthomics/models/list_reference_stores_response.py` |
| `ListReferenceStores2ErrorBody` | `amazon_healthomics/errors/list_reference_stores2_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

