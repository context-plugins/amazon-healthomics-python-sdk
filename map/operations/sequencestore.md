<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sequencestore — operations

Accessor: `client.sequencestore` · Source: `amazon_healthomics/apis/sequencestore.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sequencestore.abort_multipart_read_set_upload

- **Route**: `DELETE /sequencestore/{sequenceStoreId}/upload/{uploadId}/abort`
- **Auth**: `sigv4`
- **Signature**: `def abort_multipart_read_set_upload(sequence_store_id: str, upload_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`, `upload_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `upload_id` — path `uploadId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AbortMultipartReadSetUploadErrorBody]`
- **Error**: `AbortMultipartReadSetUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AbortMultipartReadSetUploadErrorBody` | `amazon_healthomics/errors/abort_multipart_read_set_upload_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.batch_delete_read_set

- **Route**: `POST /sequencestore/{sequenceStoreId}/readset/batch/delete`
- **Auth**: `sigv4`
- **Signature**: `def batch_delete_read_set(sequence_store_id: str, *, body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteReadSetResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteReadSetResponse, BatchDeleteReadSetErrorBody]`
- **Error**: `BatchDeleteReadSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreReadsetBatchDeleteRequest` | `amazon_healthomics/models/sequencestore_readset_batch_delete_request.py` |
| `SequencestoreReadsetBatchDeleteRequestDict` | `amazon_healthomics/models/sequencestore_readset_batch_delete_request.py` |
| `BatchDeleteReadSetResponse` | `amazon_healthomics/models/batch_delete_read_set_response.py` |
| `BatchDeleteReadSetErrorBody` | `amazon_healthomics/errors/batch_delete_read_set_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.complete_multipart_read_set_upload

- **Route**: `POST /sequencestore/{sequenceStoreId}/upload/{uploadId}/complete`
- **Auth**: `sigv4`
- **Signature**: `def complete_multipart_read_set_upload(sequence_store_id: str, upload_id: str, *, body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`, `upload_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `upload_id` — path `uploadId` · `body` — JSON body
- **Returns (parsed)**: `CompleteMultipartReadSetUploadResponse`
- **Returns (raw)**: `ApiResult[CompleteMultipartReadSetUploadResponse, CompleteMultipartReadSetUploadErrorBody]`
- **Error**: `CompleteMultipartReadSetUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreUploadCompleteRequest` | `amazon_healthomics/models/sequencestore_upload_complete_request.py` |
| `SequencestoreUploadCompleteRequestDict` | `amazon_healthomics/models/sequencestore_upload_complete_request.py` |
| `CompleteMultipartReadSetUploadResponse` | `amazon_healthomics/models/complete_multipart_read_set_upload_response.py` |
| `CompleteMultipartReadSetUploadErrorBody` | `amazon_healthomics/errors/complete_multipart_read_set_upload_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.create_multipart_read_set_upload

- **Route**: `POST /sequencestore/{sequenceStoreId}/upload`
- **Auth**: `sigv4`
- **Signature**: `def create_multipart_read_set_upload(sequence_store_id: str, *, body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `CreateMultipartReadSetUploadResponse`
- **Returns (raw)**: `ApiResult[CreateMultipartReadSetUploadResponse, CreateMultipartReadSetUploadErrorBody]`
- **Error**: `CreateMultipartReadSetUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreUploadRequest` | `amazon_healthomics/models/sequencestore_upload_request.py` |
| `SequencestoreUploadRequestDict` | `amazon_healthomics/models/sequencestore_upload_request.py` |
| `CreateMultipartReadSetUploadResponse` | `amazon_healthomics/models/create_multipart_read_set_upload_response.py` |
| `CreateMultipartReadSetUploadErrorBody` | `amazon_healthomics/errors/create_multipart_read_set_upload_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.create_sequence_store

- **Route**: `POST /sequencestore`
- **Auth**: `sigv4`
- **Signature**: `def create_sequence_store(*, body: SequencestoreRequest | SequencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSequenceStoreResponse`
- **Returns (raw)**: `ApiResult[CreateSequenceStoreResponse, CreateSequenceStoreErrorBody]`
- **Error**: `CreateSequenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreRequest` | `amazon_healthomics/models/sequencestore_request.py` |
| `SequencestoreRequestDict` | `amazon_healthomics/models/sequencestore_request.py` |
| `CreateSequenceStoreResponse` | `amazon_healthomics/models/create_sequence_store_response.py` |
| `CreateSequenceStoreErrorBody` | `amazon_healthomics/errors/create_sequence_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.delete_sequence_store

- **Route**: `DELETE /sequencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_sequence_store(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSequenceStoreErrorBody]`
- **Error**: `DeleteSequenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSequenceStoreErrorBody` | `amazon_healthomics/errors/delete_sequence_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_read_set

- **Route**: `GET /sequencestore/{sequenceStoreId}/readset/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_read_set(id_: str, sequence_store_id: str, part_number: int, *, file: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `sequence_store_id`, `part_number`
- **Params**: `id_` — path `id` · `sequence_store_id` — path `sequenceStoreId` · `part_number` — query `partNumber` · `file` — query
- **Returns (parsed)**: `GetReadSetResponse`
- **Returns (raw)**: `ApiResult[GetReadSetResponse, GetReadSetErrorBody]`
- **Error**: `GetReadSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ConflictException` [409] · `RangeNotSatisfiableException` [416] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReadSetResponse` | `amazon_healthomics/models/get_read_set_response.py` |
| `GetReadSetErrorBody` | `amazon_healthomics/errors/get_read_set_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ConflictException` | `amazon_healthomics/models/conflict_exception.py` |
| `RangeNotSatisfiableException` | `amazon_healthomics/models/range_not_satisfiable_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_read_set_activation_job

- **Route**: `GET /sequencestore/{sequenceStoreId}/activationjob/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_read_set_activation_job(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `sequence_store_id`
- **Params**: `id_` — path `id` · `sequence_store_id` — path `sequenceStoreId`
- **Returns (parsed)**: `GetReadSetActivationJobResponse`
- **Returns (raw)**: `ApiResult[GetReadSetActivationJobResponse, GetReadSetActivationJobErrorBody]`
- **Error**: `GetReadSetActivationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReadSetActivationJobResponse` | `amazon_healthomics/models/get_read_set_activation_job_response.py` |
| `GetReadSetActivationJobErrorBody` | `amazon_healthomics/errors/get_read_set_activation_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_read_set_export_job

- **Route**: `GET /sequencestore/{sequenceStoreId}/exportjob/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_read_set_export_job(sequence_store_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`, `id_`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `id_` — path `id`
- **Returns (parsed)**: `GetReadSetExportJobResponse`
- **Returns (raw)**: `ApiResult[GetReadSetExportJobResponse, GetReadSetExportJobErrorBody]`
- **Error**: `GetReadSetExportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReadSetExportJobResponse` | `amazon_healthomics/models/get_read_set_export_job_response.py` |
| `GetReadSetExportJobErrorBody` | `amazon_healthomics/errors/get_read_set_export_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_read_set_import_job

- **Route**: `GET /sequencestore/{sequenceStoreId}/importjob/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_read_set_import_job(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `sequence_store_id`
- **Params**: `id_` — path `id` · `sequence_store_id` — path `sequenceStoreId`
- **Returns (parsed)**: `GetReadSetImportJobResponse`
- **Returns (raw)**: `ApiResult[GetReadSetImportJobResponse, GetReadSetImportJobErrorBody]`
- **Error**: `GetReadSetImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReadSetImportJobResponse` | `amazon_healthomics/models/get_read_set_import_job_response.py` |
| `GetReadSetImportJobErrorBody` | `amazon_healthomics/errors/get_read_set_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_read_set_metadata

- **Route**: `GET /sequencestore/{sequenceStoreId}/readset/{id}/metadata`
- **Auth**: `sigv4`
- **Signature**: `def get_read_set_metadata(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `sequence_store_id`
- **Params**: `id_` — path `id` · `sequence_store_id` — path `sequenceStoreId`
- **Returns (parsed)**: `GetReadSetMetadataResponse`
- **Returns (raw)**: `ApiResult[GetReadSetMetadataResponse, GetReadSetMetadataErrorBody]`
- **Error**: `GetReadSetMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReadSetMetadataResponse` | `amazon_healthomics/models/get_read_set_metadata_response.py` |
| `GetReadSetMetadataErrorBody` | `amazon_healthomics/errors/get_read_set_metadata_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.get_sequence_store

- **Route**: `GET /sequencestore/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_sequence_store(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetSequenceStoreResponse`
- **Returns (raw)**: `ApiResult[GetSequenceStoreResponse, GetSequenceStoreErrorBody]`
- **Error**: `GetSequenceStoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSequenceStoreResponse` | `amazon_healthomics/models/get_sequence_store_response.py` |
| `GetSequenceStoreErrorBody` | `amazon_healthomics/errors/get_sequence_store_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_multipart_read_set_uploads

- **Route**: `POST /sequencestore/{sequenceStoreId}/uploads`
- **Auth**: `sigv4`
- **Signature**: `def list_multipart_read_set_uploads(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMultipartReadSetUploadsResponse`
- **Returns (raw)**: `ApiResult[ListMultipartReadSetUploadsResponse, ListMultipartReadSetUploadsErrorBody]`
- **Error**: `ListMultipartReadSetUploadsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMultipartReadSetUploadsResponse` | `amazon_healthomics/models/list_multipart_read_set_uploads_response.py` |
| `ListMultipartReadSetUploadsErrorBody` | `amazon_healthomics/errors/list_multipart_read_set_uploads_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_read_set_activation_jobs

- **Route**: `POST /sequencestore/{sequenceStoreId}/activationjobs`
- **Auth**: `sigv4`
- **Signature**: `def list_read_set_activation_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReadSetActivationJobsResponse`
- **Returns (raw)**: `ApiResult[ListReadSetActivationJobsResponse, ListReadSetActivationJobsErrorBody]`
- **Error**: `ListReadSetActivationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreActivationjobsRequest` | `amazon_healthomics/models/sequencestore_activationjobs_request.py` |
| `SequencestoreActivationjobsRequestDict` | `amazon_healthomics/models/sequencestore_activationjobs_request.py` |
| `ListReadSetActivationJobsResponse` | `amazon_healthomics/models/list_read_set_activation_jobs_response.py` |
| `ListReadSetActivationJobsErrorBody` | `amazon_healthomics/errors/list_read_set_activation_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_read_set_export_jobs

- **Route**: `POST /sequencestore/{sequenceStoreId}/exportjobs`
- **Auth**: `sigv4`
- **Signature**: `def list_read_set_export_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReadSetExportJobsResponse`
- **Returns (raw)**: `ApiResult[ListReadSetExportJobsResponse, ListReadSetExportJobsErrorBody]`
- **Error**: `ListReadSetExportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreExportjobsRequest` | `amazon_healthomics/models/sequencestore_exportjobs_request.py` |
| `SequencestoreExportjobsRequestDict` | `amazon_healthomics/models/sequencestore_exportjobs_request.py` |
| `ListReadSetExportJobsResponse` | `amazon_healthomics/models/list_read_set_export_jobs_response.py` |
| `ListReadSetExportJobsErrorBody` | `amazon_healthomics/errors/list_read_set_export_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_read_set_import_jobs

- **Route**: `POST /sequencestore/{sequenceStoreId}/importjobs`
- **Auth**: `sigv4`
- **Signature**: `def list_read_set_import_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReadSetImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListReadSetImportJobsResponse, ListReadSetImportJobsErrorBody]`
- **Error**: `ListReadSetImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreImportjobsRequest` | `amazon_healthomics/models/sequencestore_importjobs_request.py` |
| `SequencestoreImportjobsRequestDict` | `amazon_healthomics/models/sequencestore_importjobs_request.py` |
| `ListReadSetImportJobsResponse` | `amazon_healthomics/models/list_read_set_import_jobs_response.py` |
| `ListReadSetImportJobsErrorBody` | `amazon_healthomics/errors/list_read_set_import_jobs_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_read_set_upload_parts

- **Route**: `POST /sequencestore/{sequenceStoreId}/upload/{uploadId}/parts`
- **Auth**: `sigv4`
- **Signature**: `def list_read_set_upload_parts(sequence_store_id: str, upload_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`, `upload_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `upload_id` — path `uploadId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReadSetUploadPartsResponse`
- **Returns (raw)**: `ApiResult[ListReadSetUploadPartsResponse, ListReadSetUploadPartsErrorBody]`
- **Error**: `ListReadSetUploadPartsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreUploadPartsRequest` | `amazon_healthomics/models/sequencestore_upload_parts_request.py` |
| `SequencestoreUploadPartsRequestDict` | `amazon_healthomics/models/sequencestore_upload_parts_request.py` |
| `ListReadSetUploadPartsResponse` | `amazon_healthomics/models/list_read_set_upload_parts_response.py` |
| `ListReadSetUploadPartsErrorBody` | `amazon_healthomics/errors/list_read_set_upload_parts_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.list_read_sets

- **Route**: `POST /sequencestore/{sequenceStoreId}/readsets`
- **Auth**: `sigv4`
- **Signature**: `def list_read_sets(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListReadSetsResponse`
- **Returns (raw)**: `ApiResult[ListReadSetsResponse, ListReadSetsErrorBody]`
- **Error**: `ListReadSetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreReadsetsRequest` | `amazon_healthomics/models/sequencestore_readsets_request.py` |
| `SequencestoreReadsetsRequestDict` | `amazon_healthomics/models/sequencestore_readsets_request.py` |
| `ListReadSetsResponse` | `amazon_healthomics/models/list_read_sets_response.py` |
| `ListReadSetsErrorBody` | `amazon_healthomics/errors/list_read_sets_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.start_read_set_activation_job

- **Route**: `POST /sequencestore/{sequenceStoreId}/activationjob`
- **Auth**: `sigv4`
- **Signature**: `def start_read_set_activation_job(sequence_store_id: str, *, body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `StartReadSetActivationJobResponse`
- **Returns (raw)**: `ApiResult[StartReadSetActivationJobResponse, StartReadSetActivationJobErrorBody]`
- **Error**: `StartReadSetActivationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreActivationjobRequest` | `amazon_healthomics/models/sequencestore_activationjob_request.py` |
| `SequencestoreActivationjobRequestDict` | `amazon_healthomics/models/sequencestore_activationjob_request.py` |
| `StartReadSetActivationJobResponse` | `amazon_healthomics/models/start_read_set_activation_job_response.py` |
| `StartReadSetActivationJobErrorBody` | `amazon_healthomics/errors/start_read_set_activation_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.start_read_set_export_job

- **Route**: `POST /sequencestore/{sequenceStoreId}/exportjob`
- **Auth**: `sigv4`
- **Signature**: `def start_read_set_export_job(sequence_store_id: str, *, body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `StartReadSetExportJobResponse`
- **Returns (raw)**: `ApiResult[StartReadSetExportJobResponse, StartReadSetExportJobErrorBody]`
- **Error**: `StartReadSetExportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreExportjobRequest` | `amazon_healthomics/models/sequencestore_exportjob_request.py` |
| `SequencestoreExportjobRequestDict` | `amazon_healthomics/models/sequencestore_exportjob_request.py` |
| `StartReadSetExportJobResponse` | `amazon_healthomics/models/start_read_set_export_job_response.py` |
| `StartReadSetExportJobErrorBody` | `amazon_healthomics/errors/start_read_set_export_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.start_read_set_import_job

- **Route**: `POST /sequencestore/{sequenceStoreId}/importjob`
- **Auth**: `sigv4`
- **Signature**: `def start_read_set_import_job(sequence_store_id: str, *, body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `body` — JSON body
- **Returns (parsed)**: `StartReadSetImportJobResponse`
- **Returns (raw)**: `ApiResult[StartReadSetImportJobResponse, StartReadSetImportJobErrorBody]`
- **Error**: `StartReadSetImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequencestoreImportjobRequest` | `amazon_healthomics/models/sequencestore_importjob_request.py` |
| `SequencestoreImportjobRequestDict` | `amazon_healthomics/models/sequencestore_importjob_request.py` |
| `StartReadSetImportJobResponse` | `amazon_healthomics/models/start_read_set_import_job_response.py` |
| `StartReadSetImportJobErrorBody` | `amazon_healthomics/errors/start_read_set_import_job_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.sequencestore.upload_read_set_part

- **Route**: `PUT /sequencestore/{sequenceStoreId}/upload/{uploadId}/part`
- **Auth**: `sigv4`
- **Signature**: `def upload_read_set_part(sequence_store_id: str, upload_id: str, part_source: str, part_number: int, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `sequence_store_id`, `upload_id`, `part_source`, `part_number`
- **Params**: `sequence_store_id` — path `sequenceStoreId` · `upload_id` — path `uploadId` · `part_source` — query `partSource` · `part_number` — query `partNumber` · `body` — JSON body
- **Returns (parsed)**: `UploadReadSetPartResponse`
- **Returns (raw)**: `ApiResult[UploadReadSetPartResponse, UploadReadSetPartErrorBody]`
- **Error**: `UploadReadSetPartErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UploadReadSetPartResponse` | `amazon_healthomics/models/upload_read_set_part_response.py` |
| `UploadReadSetPartErrorBody` | `amazon_healthomics/errors/upload_read_set_part_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

