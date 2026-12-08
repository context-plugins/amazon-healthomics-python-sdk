<!-- Generated file — do not edit; regenerated with the SDK. -->

# S3Accesspolicy — operations

Accessor: `client.s3_accesspolicy` · Source: `amazon_healthomics/apis/s3_accesspolicy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.s3_accesspolicy.delete_s3_access_policy

- **Route**: `DELETE /s3accesspolicy/{s3AccessPointArn}`
- **Auth**: `sigv4`
- **Signature**: `def delete_s3_access_policy(s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `s3_access_point_arn`
- **Params**: `s3_access_point_arn` — path `s3AccessPointArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteS3AccessPolicyErrorBody]`
- **Error**: `DeleteS3AccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteS3AccessPolicyErrorBody` | `amazon_healthomics/errors/delete_s3_access_policy_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.s3_accesspolicy.get_s3_access_policy

- **Route**: `GET /s3accesspolicy/{s3AccessPointArn}`
- **Auth**: `sigv4`
- **Signature**: `def get_s3_access_policy(s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `s3_access_point_arn`
- **Params**: `s3_access_point_arn` — path `s3AccessPointArn`
- **Returns (parsed)**: `GetS3AccessPolicyResponse`
- **Returns (raw)**: `ApiResult[GetS3AccessPolicyResponse, GetS3AccessPolicyErrorBody]`
- **Error**: `GetS3AccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetS3AccessPolicyResponse` | `amazon_healthomics/models/get_s3_access_policy_response.py` |
| `GetS3AccessPolicyErrorBody` | `amazon_healthomics/errors/get_s3_access_policy_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthomics/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

### client.s3_accesspolicy.put_s3_access_policy

- **Route**: `PUT /s3accesspolicy/{s3AccessPointArn}`
- **Auth**: `sigv4`
- **Signature**: `def put_s3_access_policy(s3_access_point_arn: str, *, body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `s3_access_point_arn`
- **Params**: `s3_access_point_arn` — path `s3AccessPointArn` · `body` — JSON body
- **Returns (parsed)**: `PutS3AccessPolicyResponse`
- **Returns (raw)**: `ApiResult[PutS3AccessPolicyResponse, PutS3AccessPolicyErrorBody]`
- **Error**: `PutS3AccessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotSupportedOperationException` [405] · `RequestTimeoutException` [408] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `S3AccesspolicyRequest` | `amazon_healthomics/models/s3_accesspolicy_request.py` |
| `S3AccesspolicyRequestDict` | `amazon_healthomics/models/s3_accesspolicy_request.py` |
| `PutS3AccessPolicyResponse` | `amazon_healthomics/models/put_s3_access_policy_response.py` |
| `PutS3AccessPolicyErrorBody` | `amazon_healthomics/errors/put_s3_access_policy_error.py` |
| `ValidationException` | `amazon_healthomics/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthomics/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthomics/models/resource_not_found_exception.py` |
| `NotSupportedOperationException` | `amazon_healthomics/models/not_supported_operation_exception.py` |
| `RequestTimeoutException` | `amazon_healthomics/models/request_timeout_exception.py` |
| `ThrottlingException` | `amazon_healthomics/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthomics/models/internal_server_exception.py` |

