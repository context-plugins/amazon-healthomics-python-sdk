<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImportApi — operations

Accessor: `client.import_api` · Source: `amazon_healthomics/apis/import_api.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.import_api.cancel_annotation_import_job

- **Route**: `DELETE /import/annotation/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def cancel_annotation_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAnnotationImportJobErrorBody]`
- **Error**: `CancelAnnotationImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAnnotationImportJobErrorBody` | `amazon_healthomics/errors/cancel_annotation_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.cancel_variant_import_job

- **Route**: `DELETE /import/variant/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def cancel_variant_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelVariantImportJobErrorBody]`
- **Error**: `CancelVariantImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelVariantImportJobErrorBody` | `amazon_healthomics/errors/cancel_variant_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.get_annotation_import_job

- **Route**: `GET /import/annotation/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_annotation_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `GetAnnotationImportResponse`
- **Returns (raw)**: `ApiResult[GetAnnotationImportResponse, GetAnnotationImportJobErrorBody]`
- **Error**: `GetAnnotationImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAnnotationImportResponse` | `amazon_healthomics/models/get_annotation_import_response.py` |
| `GetAnnotationImportJobErrorBody` | `amazon_healthomics/errors/get_annotation_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.get_variant_import_job

- **Route**: `GET /import/variant/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_variant_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId`
- **Returns (parsed)**: `GetVariantImportResponse`
- **Returns (raw)**: `ApiResult[GetVariantImportResponse, GetVariantImportJobErrorBody]`
- **Error**: `GetVariantImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVariantImportResponse` | `amazon_healthomics/models/get_variant_import_response.py` |
| `GetVariantImportJobErrorBody` | `amazon_healthomics/errors/get_variant_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.list_annotation_import_jobs

- **Route**: `POST /import/annotations`
- **Auth**: `sigv4`
- **Signature**: `def list_annotation_import_jobs(*, max_results: int | None = None, next_token: str | None = None, body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListAnnotationImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListAnnotationImportJobsResponse, ListAnnotationImportJobsErrorBody]`
- **Error**: `ListAnnotationImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportAnnotationsRequest` | `amazon_healthomics/models/import_annotations_request.py` |
| `ImportAnnotationsRequestDict` | `amazon_healthomics/models/import_annotations_request.py` |
| `ListAnnotationImportJobsResponse` | `amazon_healthomics/models/list_annotation_import_jobs_response.py` |
| `ListAnnotationImportJobsErrorBody` | `amazon_healthomics/errors/list_annotation_import_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.list_variant_import_jobs

- **Route**: `POST /import/variants`
- **Auth**: `sigv4`
- **Signature**: `def list_variant_import_jobs(*, max_results: int | None = None, next_token: str | None = None, body: ImportVariantsRequest | ImportVariantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListVariantImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListVariantImportJobsResponse, ListVariantImportJobsErrorBody]`
- **Error**: `ListVariantImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportVariantsRequest` | `amazon_healthomics/models/import_variants_request.py` |
| `ImportVariantsRequestDict` | `amazon_healthomics/models/import_variants_request.py` |
| `ListVariantImportJobsResponse` | `amazon_healthomics/models/list_variant_import_jobs_response.py` |
| `ListVariantImportJobsErrorBody` | `amazon_healthomics/errors/list_variant_import_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.start_annotation_import_job

- **Route**: `POST /import/annotation`
- **Auth**: `sigv4`
- **Signature**: `def start_annotation_import_job(*, body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartAnnotationImportResponse`
- **Returns (raw)**: `ApiResult[StartAnnotationImportResponse, StartAnnotationImportJobErrorBody]`
- **Error**: `StartAnnotationImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportAnnotationRequest` | `amazon_healthomics/models/import_annotation_request.py` |
| `ImportAnnotationRequestDict` | `amazon_healthomics/models/import_annotation_request.py` |
| `StartAnnotationImportResponse` | `amazon_healthomics/models/start_annotation_import_response.py` |
| `StartAnnotationImportJobErrorBody` | `amazon_healthomics/errors/start_annotation_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.import_api.start_variant_import_job

- **Route**: `POST /import/variant`
- **Auth**: `sigv4`
- **Signature**: `def start_variant_import_job(*, body: ImportVariantRequest | ImportVariantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartVariantImportResponse`
- **Returns (raw)**: `ApiResult[StartVariantImportResponse, StartVariantImportJobErrorBody]`
- **Error**: `StartVariantImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportVariantRequest` | `amazon_healthomics/models/import_variant_request.py` |
| `ImportVariantRequestDict` | `amazon_healthomics/models/import_variant_request.py` |
| `StartVariantImportResponse` | `amazon_healthomics/models/start_variant_import_response.py` |
| `StartVariantImportJobErrorBody` | `amazon_healthomics/errors/start_variant_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

