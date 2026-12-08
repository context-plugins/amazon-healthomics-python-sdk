# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonHealthomicsClient](amazon_healthomics/client.py)

## AnnotationStore

> Source: [AnnotationStore](amazon_healthomics/apis/annotation_store.py)

<details>
<summary><code>def create_annotation_store(*, body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Creates an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_store.with_raw_response.create_annotation_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStoreErrorBody
```

**Async**

```python
result = await async_client.annotation_store.with_raw_response.create_annotation_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AnnotationStoreRequest](amazon_healthomics/models/annotation_store_request.py) \| [AnnotationStoreRequestDict](amazon_healthomics/models/annotation_store_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateAnnotationStoreResponse](amazon_healthomics/models/create_annotation_store_response.py), [CreateAnnotationStoreErrorBody](amazon_healthomics/errors/create_annotation_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAnnotationStoreResponse](amazon_healthomics/models/create_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAnnotationStoreErrorBody](amazon_healthomics/errors/create_annotation_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_annotation_store(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Deletes an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_store.with_raw_response.delete_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreErrorBody
```

**Async**

```python
result = await async_client.annotation_store.with_raw_response.delete_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>force</code> | <code>str \| None</code> | Whether to force deletion.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteAnnotationStoreResponse](amazon_healthomics/models/delete_annotation_store_response.py), [DeleteAnnotationStoreErrorBody](amazon_healthomics/errors/delete_annotation_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAnnotationStoreResponse](amazon_healthomics/models/delete_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnnotationStoreErrorBody](amazon_healthomics/errors/delete_annotation_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_annotation_store(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_store.with_raw_response.get_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStoreErrorBody
```

**Async**

```python
result = await async_client.annotation_store.with_raw_response.get_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetAnnotationStoreResponse](amazon_healthomics/models/get_annotation_store_response.py), [GetAnnotationStoreErrorBody](amazon_healthomics/errors/get_annotation_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnnotationStoreResponse](amazon_healthomics/models/get_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnnotationStoreErrorBody](amazon_healthomics/errors/get_annotation_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_annotation_store(name: str, *, body: AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Updates an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_store.with_raw_response.update_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStoreErrorBody
```

**Async**

```python
result = await async_client.annotation_store.with_raw_response.update_annotation_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A name for the store. |
| <code>body</code> | <code>[AnnotationStoreRequestUpdateAnnotationStore](amazon_healthomics/models/annotation_store_request_update_annotation_store.py) \| [AnnotationStoreRequestUpdateAnnotationStoreDict](amazon_healthomics/models/annotation_store_request_update_annotation_store.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateAnnotationStoreResponse](amazon_healthomics/models/update_annotation_store_response.py), [UpdateAnnotationStoreErrorBody](amazon_healthomics/errors/update_annotation_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAnnotationStoreResponse](amazon_healthomics/models/update_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAnnotationStoreErrorBody](amazon_healthomics/errors/update_annotation_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnnotationStores

> Source: [AnnotationStores](amazon_healthomics/apis/annotation_stores.py)

<details>
<summary><code>def create_annotation_store2(*, body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Creates an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_stores.with_raw_response.create_annotation_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStore2ErrorBody
```

**Async**

```python
result = await async_client.annotation_stores.with_raw_response.create_annotation_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AnnotationStoreRequest](amazon_healthomics/models/annotation_store_request.py) \| [AnnotationStoreRequestDict](amazon_healthomics/models/annotation_store_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateAnnotationStoreResponse](amazon_healthomics/models/create_annotation_store_response.py), [CreateAnnotationStore2ErrorBody](amazon_healthomics/errors/create_annotation_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAnnotationStoreResponse](amazon_healthomics/models/create_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAnnotationStore2ErrorBody](amazon_healthomics/errors/create_annotation_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_annotation_store2(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Deletes an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_stores.with_raw_response.delete_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStore2ErrorBody
```

**Async**

```python
result = await async_client.annotation_stores.with_raw_response.delete_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>force</code> | <code>str \| None</code> | Whether to force deletion.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteAnnotationStoreResponse](amazon_healthomics/models/delete_annotation_store_response.py), [DeleteAnnotationStore2ErrorBody](amazon_healthomics/errors/delete_annotation_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAnnotationStoreResponse](amazon_healthomics/models/delete_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnnotationStore2ErrorBody](amazon_healthomics/errors/delete_annotation_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_annotation_store2(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_stores.with_raw_response.get_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStore2ErrorBody
```

**Async**

```python
result = await async_client.annotation_stores.with_raw_response.get_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetAnnotationStoreResponse](amazon_healthomics/models/get_annotation_store_response.py), [GetAnnotationStore2ErrorBody](amazon_healthomics/errors/get_annotation_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnnotationStoreResponse](amazon_healthomics/models/get_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnnotationStore2ErrorBody](amazon_healthomics/errors/get_annotation_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_annotation_stores(*, max_results: int | None = None, next_token: str | None = None, body: AnnotationStoresRequest | AnnotationStoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnnotationStoresResponse, ListAnnotationStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Retrieves a list of annotation stores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_stores.with_raw_response.list_annotation_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoresErrorBody
```

**Async**

```python
result = await async_client.annotation_stores.with_raw_response.list_annotation_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of stores to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AnnotationStoresRequest](amazon_healthomics/models/annotation_stores_request.py) \| [AnnotationStoresRequestDict](amazon_healthomics/models/annotation_stores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListAnnotationStoresResponse](amazon_healthomics/models/list_annotation_stores_response.py), [ListAnnotationStoresErrorBody](amazon_healthomics/errors/list_annotation_stores_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnnotationStoresResponse](amazon_healthomics/models/list_annotation_stores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnnotationStoresErrorBody](amazon_healthomics/errors/list_annotation_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_annotation_store2(name: str, *, body: AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Updates an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.annotation_stores.with_raw_response.update_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStore2ErrorBody
```

**Async**

```python
result = await async_client.annotation_stores.with_raw_response.update_annotation_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A name for the store. |
| <code>body</code> | <code>[AnnotationStoreRequestUpdateAnnotationStore](amazon_healthomics/models/annotation_store_request_update_annotation_store.py) \| [AnnotationStoreRequestUpdateAnnotationStoreDict](amazon_healthomics/models/annotation_store_request_update_annotation_store.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateAnnotationStoreResponse](amazon_healthomics/models/update_annotation_store_response.py), [UpdateAnnotationStore2ErrorBody](amazon_healthomics/errors/update_annotation_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAnnotationStoreResponse](amazon_healthomics/models/update_annotation_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAnnotationStore2ErrorBody](amazon_healthomics/errors/update_annotation_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Configuration

> Source: [Configuration](amazon_healthomics/apis/configuration.py)

<details>
<summary><code>def create_configuration(*, body: ConfigurationRequest | ConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConfigurationResponse, CreateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.create_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfigurationErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.create_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConfigurationRequest](amazon_healthomics/models/configuration_request.py) \| [ConfigurationRequestDict](amazon_healthomics/models/configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateConfigurationResponse](amazon_healthomics/models/create_configuration_response.py), [CreateConfigurationErrorBody](amazon_healthomics/errors/create_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConfigurationResponse](amazon_healthomics/models/create_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConfigurationErrorBody](amazon_healthomics/errors/create_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configuration(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.delete_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.delete_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | Configuration name to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteConfigurationErrorBody](amazon_healthomics/errors/delete_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConfigurationErrorBody](amazon_healthomics/errors/delete_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_configuration(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve configuration details for specified name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.get_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigurationErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.get_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | Configuration name to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetConfigurationResponse](amazon_healthomics/models/get_configuration_response.py), [GetConfigurationErrorBody](amazon_healthomics/errors/get_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfigurationResponse](amazon_healthomics/models/get_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfigurationErrorBody](amazon_healthomics/errors/get_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configurations(*, max_results: int | None = None, starting_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConfigurationsResponse, ListConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all configurations for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.list_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationsErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.list_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Pagination token for retrieving next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListConfigurationsResponse](amazon_healthomics/models/list_configurations_response.py), [ListConfigurationsErrorBody](amazon_healthomics/errors/list_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConfigurationsResponse](amazon_healthomics/models/list_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConfigurationsErrorBody](amazon_healthomics/errors/list_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ImportApi

> Source: [ImportApi](amazon_healthomics/apis/import_api.py)

<details>
<summary><code>def cancel_annotation_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelAnnotationImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Cancels an annotation import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.cancel_annotation_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAnnotationImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.cancel_annotation_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAnnotationImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The job's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelAnnotationImportJobErrorBody](amazon_healthomics/errors/cancel_annotation_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelAnnotationImportJobErrorBody](amazon_healthomics/errors/cancel_annotation_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_variant_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelVariantImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Cancels a variant import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.cancel_variant_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelVariantImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.cancel_variant_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelVariantImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The job's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelVariantImportJobErrorBody](amazon_healthomics/errors/cancel_variant_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelVariantImportJobErrorBody](amazon_healthomics/errors/cancel_variant_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_annotation_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnnotationImportResponse, GetAnnotationImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about an annotation import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.get_annotation_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.get_annotation_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The job's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetAnnotationImportResponse](amazon_healthomics/models/get_annotation_import_response.py), [GetAnnotationImportJobErrorBody](amazon_healthomics/errors/get_annotation_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnnotationImportResponse](amazon_healthomics/models/get_annotation_import_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnnotationImportJobErrorBody](amazon_healthomics/errors/get_annotation_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_variant_import_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVariantImportResponse, GetVariantImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about a variant import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.get_variant_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.get_variant_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The job's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetVariantImportResponse](amazon_healthomics/models/get_variant_import_response.py), [GetVariantImportJobErrorBody](amazon_healthomics/errors/get_variant_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVariantImportResponse](amazon_healthomics/models/get_variant_import_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVariantImportJobErrorBody](amazon_healthomics/errors/get_variant_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_annotation_import_jobs(*, max_results: int | None = None, next_token: str | None = None, body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnnotationImportJobsResponse, ListAnnotationImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Retrieves a list of annotation import jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.list_annotation_import_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationImportJobsErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.list_annotation_import_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specifies the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ImportAnnotationsRequest](amazon_healthomics/models/import_annotations_request.py) \| [ImportAnnotationsRequestDict](amazon_healthomics/models/import_annotations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListAnnotationImportJobsResponse](amazon_healthomics/models/list_annotation_import_jobs_response.py), [ListAnnotationImportJobsErrorBody](amazon_healthomics/errors/list_annotation_import_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnnotationImportJobsResponse](amazon_healthomics/models/list_annotation_import_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnnotationImportJobsErrorBody](amazon_healthomics/errors/list_annotation_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_variant_import_jobs(*, max_results: int | None = None, next_token: str | None = None, body: ImportVariantsRequest | ImportVariantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVariantImportJobsResponse, ListVariantImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Retrieves a list of variant import jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.list_variant_import_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVariantImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVariantImportJobsErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.list_variant_import_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVariantImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVariantImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of import jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ImportVariantsRequest](amazon_healthomics/models/import_variants_request.py) \| [ImportVariantsRequestDict](amazon_healthomics/models/import_variants_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListVariantImportJobsResponse](amazon_healthomics/models/list_variant_import_jobs_response.py), [ListVariantImportJobsErrorBody](amazon_healthomics/errors/list_variant_import_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVariantImportJobsResponse](amazon_healthomics/models/list_variant_import_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVariantImportJobsErrorBody](amazon_healthomics/errors/list_variant_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_annotation_import_job(*, body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartAnnotationImportResponse, StartAnnotationImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Starts an annotation import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.start_annotation_import_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAnnotationImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnnotationImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.start_annotation_import_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAnnotationImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAnnotationImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportAnnotationRequest](amazon_healthomics/models/import_annotation_request.py) \| [ImportAnnotationRequestDict](amazon_healthomics/models/import_annotation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartAnnotationImportResponse](amazon_healthomics/models/start_annotation_import_response.py), [StartAnnotationImportJobErrorBody](amazon_healthomics/errors/start_annotation_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartAnnotationImportResponse](amazon_healthomics/models/start_annotation_import_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartAnnotationImportJobErrorBody](amazon_healthomics/errors/start_annotation_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_variant_import_job(*, body: ImportVariantRequest | ImportVariantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartVariantImportResponse, StartVariantImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Starts a variant import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.import_api.with_raw_response.start_variant_import_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartVariantImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartVariantImportJobErrorBody
```

**Async**

```python
result = await async_client.import_api.with_raw_response.start_variant_import_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartVariantImportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartVariantImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportVariantRequest](amazon_healthomics/models/import_variant_request.py) \| [ImportVariantRequestDict](amazon_healthomics/models/import_variant_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartVariantImportResponse](amazon_healthomics/models/start_variant_import_response.py), [StartVariantImportJobErrorBody](amazon_healthomics/errors/start_variant_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartVariantImportResponse](amazon_healthomics/models/start_variant_import_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartVariantImportJobErrorBody](amazon_healthomics/errors/start_variant_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_healthomics/apis/operations.py)

<details>
<summary><code>def delete_annotation_store_versions(name: str, *, force: str | None = None, body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or multiple versions of an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_annotation_store_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_annotation_store_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the annotation store from which versions are being deleted. |
| <code>force</code> | <code>str \| None</code> | Forces the deletion of an annotation store version when imports are in-progress..<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AnnotationStoreVersionsDeleteRequest](amazon_healthomics/models/annotation_store_versions_delete_request.py) \| [AnnotationStoreVersionsDeleteRequestDict](amazon_healthomics/models/annotation_store_versions_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteAnnotationStoreVersionsResponse](amazon_healthomics/models/delete_annotation_store_versions_response.py), [DeleteAnnotationStoreVersionsErrorBody](amazon_healthomics/errors/delete_annotation_store_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAnnotationStoreVersionsResponse](amazon_healthomics/models/delete_annotation_store_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnnotationStoreVersionsErrorBody](amazon_healthomics/errors/delete_annotation_store_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_annotation_store_versions(name: str, *, max_results: int | None = None, next_token: str | None = None, body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_annotation_store_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoreVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_annotation_store_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoreVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of an annotation store. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of annotation store versions to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specifies the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AnnotationStoreVersionsRequest](amazon_healthomics/models/annotation_store_versions_request.py) \| [AnnotationStoreVersionsRequestDict](amazon_healthomics/models/annotation_store_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListAnnotationStoreVersionsResponse](amazon_healthomics/models/list_annotation_store_versions_response.py), [ListAnnotationStoreVersionsErrorBody](amazon_healthomics/errors/list_annotation_store_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnnotationStoreVersionsResponse](amazon_healthomics/models/list_annotation_store_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnnotationStoreVersionsErrorBody](amazon_healthomics/errors/list_annotation_store_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_shares(*, next_token: str | None = None, max_results: int | None = None, body: SharesRequest | SharesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSharesResponse, ListSharesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific subset of the shares.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_shares()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSharesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSharesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_shares()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSharesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSharesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of shares to return in one page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SharesRequest](amazon_healthomics/models/shares_request.py) \| [SharesRequestDict](amazon_healthomics/models/shares_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListSharesResponse](amazon_healthomics/models/list_shares_response.py), [ListSharesErrorBody](amazon_healthomics/errors/list_shares_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSharesResponse](amazon_healthomics/models/list_shares_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSharesErrorBody](amazon_healthomics/errors/list_shares_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Referencestore

> Source: [Referencestore](amazon_healthomics/apis/referencestore.py)

<details>
<summary><code>def create_reference_store(*, body: ReferencestoreRequest | ReferencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateReferenceStoreResponse, CreateReferenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a reference store and returns metadata in JSON format. Reference stores are used to store reference genomes in FASTA format. A reference store is created when the first reference genome is imported. To import additional reference genomes from an Amazon S3 bucket, use the StartReferenceImportJob API operation. For more information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.create_reference_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateReferenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReferenceStoreErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.create_reference_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateReferenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReferenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReferencestoreRequest](amazon_healthomics/models/referencestore_request.py) \| [ReferencestoreRequestDict](amazon_healthomics/models/referencestore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateReferenceStoreResponse](amazon_healthomics/models/create_reference_store_response.py), [CreateReferenceStoreErrorBody](amazon_healthomics/errors/create_reference_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateReferenceStoreResponse](amazon_healthomics/models/create_reference_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateReferenceStoreErrorBody](amazon_healthomics/errors/create_reference_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_reference(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteReferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a reference genome and returns a response with no body if the operation is successful. The read set associated with the reference genome must first be deleted before deleting the reference genome. After the reference genome is deleted, you can delete the reference store using the DeleteReferenceStore API operation. For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.delete_reference("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReferenceErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.delete_reference(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The reference's ID. |
| <code>reference_store_id</code> | <code>str</code> | The reference's store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteReferenceErrorBody](amazon_healthomics/errors/delete_reference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteReferenceErrorBody](amazon_healthomics/errors/delete_reference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_reference_store(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteReferenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a reference store and returns a response with no body if the operation is successful. You can only delete a reference store when it does not contain any reference genomes. To empty a reference store, use DeleteReference. For more information about your workflow status, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.delete_reference_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReferenceStoreErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.delete_reference_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReferenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteReferenceStoreErrorBody](amazon_healthomics/errors/delete_reference_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteReferenceStoreErrorBody](amazon_healthomics/errors/delete_reference_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reference(id_: str, reference_store_id: str, part_number: int, *, file: str | None = None, range_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReferenceResponse, GetReferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Downloads parts of data from a reference genome and returns the reference file in the same format that it was uploaded. For more information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.get_reference("some example string", "some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.get_reference(
    "some example string", "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The reference's ID. |
| <code>reference_store_id</code> | <code>str</code> | The reference's store ID. |
| <code>part_number</code> | <code>int</code> | The part number to retrieve. |
| <code>file</code> | <code>str \| None</code> | The file to retrieve.<br>**Default**: <code>None</code> |
| <code>range_</code> | <code>str \| None</code> | The range to retrieve.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReferenceResponse](amazon_healthomics/models/get_reference_response.py), [GetReferenceErrorBody](amazon_healthomics/errors/get_reference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReferenceResponse](amazon_healthomics/models/get_reference_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReferenceErrorBody](amazon_healthomics/errors/get_reference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 416 | <code>[RangeNotSatisfiableException](amazon_healthomics/models/range_not_satisfiable_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reference_import_job(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReferenceImportJobResponse, GetReferenceImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Monitors the status of a reference import job. This operation can be called after calling the StartReferenceImportJob operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.get_reference_import_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceImportJobErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.get_reference_import_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The job's ID. |
| <code>reference_store_id</code> | <code>str</code> | The job's reference store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReferenceImportJobResponse](amazon_healthomics/models/get_reference_import_job_response.py), [GetReferenceImportJobErrorBody](amazon_healthomics/errors/get_reference_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReferenceImportJobResponse](amazon_healthomics/models/get_reference_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReferenceImportJobErrorBody](amazon_healthomics/errors/get_reference_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reference_metadata(id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReferenceMetadataResponse, GetReferenceMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata for a reference genome. This operation returns the number of parts, part size, and MD5 of an entire file. This operation does not return tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.get_reference_metadata("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceMetadataErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.get_reference_metadata(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The reference's ID. |
| <code>reference_store_id</code> | <code>str</code> | The reference's reference store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReferenceMetadataResponse](amazon_healthomics/models/get_reference_metadata_response.py), [GetReferenceMetadataErrorBody](amazon_healthomics/errors/get_reference_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReferenceMetadataResponse](amazon_healthomics/models/get_reference_metadata_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReferenceMetadataErrorBody](amazon_healthomics/errors/get_reference_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reference_store(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReferenceStoreResponse, GetReferenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a reference store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.get_reference_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceStoreErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.get_reference_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReferenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReferenceStoreResponse](amazon_healthomics/models/get_reference_store_response.py), [GetReferenceStoreErrorBody](amazon_healthomics/errors/get_reference_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReferenceStoreResponse](amazon_healthomics/models/get_reference_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReferenceStoreErrorBody](amazon_healthomics/errors/get_reference_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_reference_import_jobs(reference_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReferenceImportJobsResponse, ListReferenceImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata of one or more reference import jobs for a reference store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.list_reference_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceImportJobsErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.list_reference_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reference_store_id</code> | <code>str</code> | The job's reference store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ReferencestoreImportjobsRequest](amazon_healthomics/models/referencestore_importjobs_request.py) \| [ReferencestoreImportjobsRequestDict](amazon_healthomics/models/referencestore_importjobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReferenceImportJobsResponse](amazon_healthomics/models/list_reference_import_jobs_response.py), [ListReferenceImportJobsErrorBody](amazon_healthomics/errors/list_reference_import_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReferenceImportJobsResponse](amazon_healthomics/models/list_reference_import_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReferenceImportJobsErrorBody](amazon_healthomics/errors/list_reference_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_reference_stores(*, max_results: int | None = None, next_token: str | None = None, body: ReferencestoresRequest | ReferencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReferenceStoresResponse, ListReferenceStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.list_reference_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceStoresErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.list_reference_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of stores to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ReferencestoresRequest](amazon_healthomics/models/referencestores_request.py) \| [ReferencestoresRequestDict](amazon_healthomics/models/referencestores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReferenceStoresResponse](amazon_healthomics/models/list_reference_stores_response.py), [ListReferenceStoresErrorBody](amazon_healthomics/errors/list_reference_stores_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReferenceStoresResponse](amazon_healthomics/models/list_reference_stores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReferenceStoresErrorBody](amazon_healthomics/errors/list_reference_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_references(reference_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReferencesResponse, ListReferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata of one or more reference genomes in a reference store. For more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.list_references("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferencesErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.list_references("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reference_store_id</code> | <code>str</code> | The references' reference store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of references to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ReferencestoreReferencesRequest](amazon_healthomics/models/referencestore_references_request.py) \| [ReferencestoreReferencesRequestDict](amazon_healthomics/models/referencestore_references_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReferencesResponse](amazon_healthomics/models/list_references_response.py), [ListReferencesErrorBody](amazon_healthomics/errors/list_references_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReferencesResponse](amazon_healthomics/models/list_references_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReferencesErrorBody](amazon_healthomics/errors/list_references_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_reference_import_job(reference_store_id: str, *, body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartReferenceImportJobResponse, StartReferenceImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a reference genome from Amazon S3 into a specified reference store. You can have multiple reference genomes in a reference store. You can only import reference genomes one at a time into each reference store. Monitor the status of your reference import job by using the GetReferenceImportJob API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestore.with_raw_response.start_reference_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReferenceImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReferenceImportJobErrorBody
```

**Async**

```python
result = await async_client.referencestore.with_raw_response.start_reference_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReferenceImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReferenceImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>reference_store_id</code> | <code>str</code> | The job's reference store ID. |
| <code>body</code> | <code>[ReferencestoreImportjobRequest](amazon_healthomics/models/referencestore_importjob_request.py) \| [ReferencestoreImportjobRequestDict](amazon_healthomics/models/referencestore_importjob_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartReferenceImportJobResponse](amazon_healthomics/models/start_reference_import_job_response.py), [StartReferenceImportJobErrorBody](amazon_healthomics/errors/start_reference_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartReferenceImportJobResponse](amazon_healthomics/models/start_reference_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartReferenceImportJobErrorBody](amazon_healthomics/errors/start_reference_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Referencestores

> Source: [Referencestores](amazon_healthomics/apis/referencestores.py)

<details>
<summary><code>def list_reference_stores2(*, max_results: int | None = None, next_token: str | None = None, body: ReferencestoresRequest | ReferencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReferenceStoresResponse, ListReferenceStores2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.referencestores.with_raw_response.list_reference_stores2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceStores2ErrorBody
```

**Async**

```python
result = await async_client.referencestores.with_raw_response.list_reference_stores2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReferenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReferenceStores2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of stores to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ReferencestoresRequest](amazon_healthomics/models/referencestores_request.py) \| [ReferencestoresRequestDict](amazon_healthomics/models/referencestores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReferenceStoresResponse](amazon_healthomics/models/list_reference_stores_response.py), [ListReferenceStores2ErrorBody](amazon_healthomics/errors/list_reference_stores2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReferenceStoresResponse](amazon_healthomics/models/list_reference_stores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReferenceStores2ErrorBody](amazon_healthomics/errors/list_reference_stores2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Run

> Source: [Run](amazon_healthomics/apis/run.py)

<details>
<summary><code>def cancel_run(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, CancelRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a run using its ID and returns a response with no body if the operation is successful. To confirm that the run has been cancelled, use the ListRuns API operation to check that it is no longer listed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.cancel_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelRunErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.cancel_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The run's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [CancelRunErrorBody](amazon_healthomics/errors/cancel_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[CancelRunErrorBody](amazon_healthomics/errors/cancel_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_run(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a run and returns a response with no body if the operation is successful. You can only delete a run that has reached a COMPLETED, FAILED, or CANCELLED stage. A completed run has delivered an output, or was cancelled and resulted in no output. When you delete a run, only the metadata associated with the run is deleted. The run outputs remain in Amazon S3 and logs remain in CloudWatch. To verify that the workflow is deleted: Use ListRuns to confirm the workflow no longer appears in the list. Use GetRun to verify the workflow cannot be found.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.delete_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.delete_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The run's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteRunErrorBody](amazon_healthomics/errors/delete_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRunErrorBody](amazon_healthomics/errors/delete_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_run(id_: str, *, export: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRunResponse, GetRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about a specific run using its ID. Amazon Web Services HealthOmics stores a configurable number of runs, as determined by service limits, that are available to the console and API. If GetRun does not return the requested run, you can find all run logs in the CloudWatch logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.get_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.get_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The run's ID. |
| <code>export</code> | <code>list&#91;str&#93; \| None</code> | The run's export format.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetRunResponse](amazon_healthomics/models/get_run_response.py), [GetRunErrorBody](amazon_healthomics/errors/get_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRunResponse](amazon_healthomics/models/get_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRunErrorBody](amazon_healthomics/errors/get_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_run_task(id_: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRunTaskResponse, GetRunTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information about a run task using its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.get_run_task("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunTaskErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.get_run_task("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The workflow run ID. |
| <code>task_id</code> | <code>str</code> | The task's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetRunTaskResponse](amazon_healthomics/models/get_run_task_response.py), [GetRunTaskErrorBody](amazon_healthomics/errors/get_run_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRunTaskResponse](amazon_healthomics/models/get_run_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRunTaskErrorBody](amazon_healthomics/errors/get_run_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_run_tasks(id_: str, *, status: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRunTasksResponse, ListRunTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tasks and status information within their specified run. Use this operation to monitor runs and to identify which specific tasks have failed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.list_run_tasks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunTasksErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.list_run_tasks("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The run's ID. |
| <code>status</code> | <code>str \| None</code> | Filter the list by status.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of run tasks to return in one page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListRunTasksResponse](amazon_healthomics/models/list_run_tasks_response.py), [ListRunTasksErrorBody](amazon_healthomics/errors/list_run_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRunTasksResponse](amazon_healthomics/models/list_run_tasks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRunTasksErrorBody](amazon_healthomics/errors/list_run_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_runs(*, name: str | None = None, run_group_id: str | None = None, batch_id: str | None = None, starting_token: str | None = None, max_results: int | None = None, status: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRunsResponse, ListRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of runs and returns each run's metadata and status. Amazon Web Services HealthOmics stores a configurable number of runs, as determined by service limits, that are available to the console and API. If the ListRuns response doesn't include specific runs that you expected, you can find all run logs in the CloudWatch logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.list_runs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.list_runs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str \| None</code> | Filter the list by run name.<br>**Default**: <code>None</code> |
| <code>run_group_id</code> | <code>str \| None</code> | Filter the list by run group ID.<br>**Default**: <code>None</code> |
| <code>batch_id</code> | <code>str \| None</code> | Filter by batch ID.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of runs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>str \| None</code> | The status of a run.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListRunsResponse](amazon_healthomics/models/list_runs_response.py), [ListRunsErrorBody](amazon_healthomics/errors/list_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRunsResponse](amazon_healthomics/models/list_runs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRunsErrorBody](amazon_healthomics/errors/list_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_runs_in_batch(batch_id: str, *, max_items: int | None = None, starting_token: str | None = None, submission_status: str | None = None, run_setting_id: str | None = None, run_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRunsInBatchResponse, ListRunsInBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of individual workflow runs within a specific batch. Use this operation to map each runSettingId to its HealthOmics-generated runId, and to check the submission status of each run. Only one filter per call is supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.list_runs_in_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunsInBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsInBatchErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.list_runs_in_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunsInBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsInBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>batch_id</code> | <code>str</code> | The identifier portion of the run batch ARN. |
| <code>max_items</code> | <code>int \| None</code> | The maximum number of runs to return.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | A pagination token returned from a prior ListRunsInBatch call.<br>**Default**: <code>None</code> |
| <code>submission_status</code> | <code>str \| None</code> | Filter runs by submission status.<br>**Default**: <code>None</code> |
| <code>run_setting_id</code> | <code>str \| None</code> | Filter runs by the customer-provided run setting ID.<br>**Default**: <code>None</code> |
| <code>run_id</code> | <code>str \| None</code> | Filter runs by the HealthOmics-generated run ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListRunsInBatchResponse](amazon_healthomics/models/list_runs_in_batch_response.py), [ListRunsInBatchErrorBody](amazon_healthomics/errors/list_runs_in_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRunsInBatchResponse](amazon_healthomics/models/list_runs_in_batch_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRunsInBatchErrorBody](amazon_healthomics/errors/list_runs_in_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_run(*, body: RunRequest | RunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartRunResponse, StartRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a new run and returns details about the run, or duplicates an existing run. A run is a single invocation of a workflow. If you provide request IDs, Amazon Web Services HealthOmics identifies duplicate requests and starts the run only once. Monitor the progress of the run by calling the GetRun API operation. To start a new run, the following inputs are required: A service role ARN (roleArn). The run's workflow ID (workflowId, not the uuid or runId). An Amazon S3 location (outputUri) where the run outputs will be saved. All required workflow parameters (parameter), which can include optional parameters from the parameter template. The run cannot include any parameters that are not defined in the parameter template. To see all possible parameters, use the GetRun API operation. For runs with a STATIC (default) storage type, specify the required storage capacity (in gibibytes). A storage capacity value is not required for runs that use DYNAMIC storage. StartRun can also duplicate an existing run using the run's default values. You can modify these default values and/or add other optional inputs. To duplicate a run, the following inputs are required: A service role ARN (roleArn).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run.with_raw_response.start_run()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRunErrorBody
```

**Async**

```python
result = await async_client.run.with_raw_response.start_run()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunRequest](amazon_healthomics/models/run_request.py) \| [RunRequestDict](amazon_healthomics/models/run_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartRunResponse](amazon_healthomics/models/start_run_response.py), [StartRunErrorBody](amazon_healthomics/errors/start_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartRunResponse](amazon_healthomics/models/start_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartRunErrorBody](amazon_healthomics/errors/start_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RunGroup

> Source: [RunGroup](amazon_healthomics/apis/run_group.py)

<details>
<summary><code>def create_run_group(*, body: RunGroupRequest | RunGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRunGroupResponse, CreateRunGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a run group to limit the compute resources for the runs that are added to the group. Returns an ARN, ID, and tags for the run group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run_group.with_raw_response.create_run_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRunGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRunGroupErrorBody
```

**Async**

```python
result = await async_client.run_group.with_raw_response.create_run_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRunGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRunGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunGroupRequest](amazon_healthomics/models/run_group_request.py) \| [RunGroupRequestDict](amazon_healthomics/models/run_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateRunGroupResponse](amazon_healthomics/models/create_run_group_response.py), [CreateRunGroupErrorBody](amazon_healthomics/errors/create_run_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRunGroupResponse](amazon_healthomics/models/create_run_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRunGroupErrorBody](amazon_healthomics/errors/create_run_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_run_group(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRunGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a run group and returns a response with no body if the operation is successful. To verify that the run group is deleted: Use ListRunGroups to confirm the workflow no longer appears in the list. Use GetRunGroup to verify the workflow cannot be found.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run_group.with_raw_response.delete_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunGroupErrorBody
```

**Async**

```python
result = await async_client.run_group.with_raw_response.delete_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The run group's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteRunGroupErrorBody](amazon_healthomics/errors/delete_run_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRunGroupErrorBody](amazon_healthomics/errors/delete_run_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_run_group(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRunGroupResponse, GetRunGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a run group and returns its metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run_group.with_raw_response.get_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunGroupErrorBody
```

**Async**

```python
result = await async_client.run_group.with_raw_response.get_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The group's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetRunGroupResponse](amazon_healthomics/models/get_run_group_response.py), [GetRunGroupErrorBody](amazon_healthomics/errors/get_run_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRunGroupResponse](amazon_healthomics/models/get_run_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRunGroupErrorBody](amazon_healthomics/errors/get_run_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_run_groups(*, name: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRunGroupsResponse, ListRunGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all run groups and returns the metadata for each run group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run_group.with_raw_response.list_run_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunGroupsErrorBody
```

**Async**

```python
result = await async_client.run_group.with_raw_response.list_run_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str \| None</code> | The run groups' name.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of run groups to return in one page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListRunGroupsResponse](amazon_healthomics/models/list_run_groups_response.py), [ListRunGroupsErrorBody](amazon_healthomics/errors/list_run_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRunGroupsResponse](amazon_healthomics/models/list_run_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRunGroupsErrorBody](amazon_healthomics/errors/list_run_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_run_group(id_: str, *, body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateRunGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the settings of a run group and returns a response with no body if the operation is successful. You can update the following settings with UpdateRunGroup: Maximum number of CPUs Run time (measured in minutes) Number of GPUs Number of concurrent runs Group name To confirm that the settings have been successfully updated, use the ListRunGroups or GetRunGroup API operations to verify that the desired changes have been made.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.run_group.with_raw_response.update_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRunGroupErrorBody
```

**Async**

```python
result = await async_client.run_group.with_raw_response.update_run_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRunGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The group's ID. |
| <code>body</code> | <code>[RunGroupRequestUpdateRunGroup](amazon_healthomics/models/run_group_request_update_run_group.py) \| [RunGroupRequestUpdateRunGroupDict](amazon_healthomics/models/run_group_request_update_run_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [UpdateRunGroupErrorBody](amazon_healthomics/errors/update_run_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRunGroupErrorBody](amazon_healthomics/errors/update_run_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Runbatch

> Source: [Runbatch](amazon_healthomics/apis/runbatch.py)

<details>
<summary><code>def cancel_run_batch(*, body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelRunBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels all runs within a specified batch. This operation prevents not-yet-submitted runs from starting and submits CancelRun requests for runs that have already started. Cancel is only allowed on batches in PENDING, SUBMITTING, or INPROGRESS state. Cancel operations are non-atomic and may be partially successful. Use GetBatch to review successfulCancelSubmissionCount and failedCancelSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed at a time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.cancel_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelRunBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.cancel_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelRunBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunBatchCancelRequest](amazon_healthomics/models/run_batch_cancel_request.py) \| [RunBatchCancelRequestDict](amazon_healthomics/models/run_batch_cancel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelRunBatchErrorBody](amazon_healthomics/errors/cancel_run_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelRunBatchErrorBody](amazon_healthomics/errors/cancel_run_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_batch(batch_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a run batch resource and its associated metadata. This operation does not delete the individual workflow runs. To delete the runs, call DeleteRunBatch before calling DeleteBatch. DeleteBatch requires the batch to be in a terminal state: PROCESSED, FAILED, CANCELLED, RUNS_DELETE_FAILED, or RUNS_DELETED. After DeleteBatch completes, the batch metadata is no longer accessible. You cannot call GetBatch, ListRunsInBatch, DeleteRunBatch, or CancelRunBatch on a deleted batch.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.delete_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.delete_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>batch_id</code> | <code>str</code> | The identifier portion of the run batch ARN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteBatchErrorBody](amazon_healthomics/errors/delete_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBatchErrorBody](amazon_healthomics/errors/delete_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_run_batch(*, body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRunBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the individual workflow runs within a batch. This operation is separate from DeleteBatch, which removes the batch metadata. Delete is only allowed on batches in PROCESSED or CANCELLED state. Delete operations are non-atomic and may be partially successful. Use GetBatch to review successfulDeleteSubmissionCount and failedDeleteSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed at a time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.delete_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.delete_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunBatchDeleteRequest](amazon_healthomics/models/run_batch_delete_request.py) \| [RunBatchDeleteRequestDict](amazon_healthomics/models/run_batch_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRunBatchErrorBody](amazon_healthomics/errors/delete_run_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRunBatchErrorBody](amazon_healthomics/errors/delete_run_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch(batch_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBatchResponse, GetBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details and current status for a specific run batch, including submission progress and run execution counts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.get_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.get_batch("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>batch_id</code> | <code>str</code> | The identifier portion of the run batch ARN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetBatchResponse](amazon_healthomics/models/get_batch_response.py), [GetBatchErrorBody](amazon_healthomics/errors/get_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBatchResponse](amazon_healthomics/models/get_batch_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBatchErrorBody](amazon_healthomics/errors/get_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_batch(*, max_items: int | None = None, starting_token: str | None = None, status: str | None = None, name: str | None = None, run_group_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBatchResponse, ListBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of run batches in your account, with optional filtering by status, name, or run group. Results are paginated. Only one filter per call is supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.list_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.list_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_items</code> | <code>int \| None</code> | The maximum number of batches to return. If not specified, defaults to 100.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | A pagination token returned from a prior ListBatch call.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>str \| None</code> | Filter batches by status.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | Filter batches by name.<br>**Default**: <code>None</code> |
| <code>run_group_id</code> | <code>str \| None</code> | Filter batches by run group ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListBatchResponse](amazon_healthomics/models/list_batch_response.py), [ListBatchErrorBody](amazon_healthomics/errors/list_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBatchResponse](amazon_healthomics/models/list_batch_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBatchErrorBody](amazon_healthomics/errors/list_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_run_batch(*, body: RunBatchRequest | RunBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartRunBatchResponse, StartRunBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a batch of workflow runs. You can group up to 100,000 runs into a single batch that share a common configuration defined in defaultRunSetting. Per-run overrides can be provided either inline via inlineSettings (up to 100 runs) or via a JSON file stored in Amazon S3 via s3UriSettings (up to 100,000 runs). StartRunBatch validates common fields synchronously and returns immediately with a batch ID and status CREATING. The batch transitions to PENDING once initial setup completes. Runs are then submitted gradually and asynchronously at a rate governed by your StartRun throughput quota.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runbatch.with_raw_response.start_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRunBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRunBatchErrorBody
```

**Async**

```python
result = await async_client.runbatch.with_raw_response.start_run_batch()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartRunBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRunBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunBatchRequest](amazon_healthomics/models/run_batch_request.py) \| [RunBatchRequestDict](amazon_healthomics/models/run_batch_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartRunBatchResponse](amazon_healthomics/models/start_run_batch_response.py), [StartRunBatchErrorBody](amazon_healthomics/errors/start_run_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartRunBatchResponse](amazon_healthomics/models/start_run_batch_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartRunBatchErrorBody](amazon_healthomics/errors/start_run_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Runcache

> Source: [Runcache](amazon_healthomics/apis/runcache.py)

<details>
<summary><code>def create_run_cache(*, body: RunCacheRequest | RunCacheRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRunCacheResponse, CreateRunCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a run cache to store and reference task outputs from completed private runs. Specify an Amazon S3 location where Amazon Web Services HealthOmics saves the cached data. This data must be immediately accessible and not in an archived state. You can save intermediate task files to a run cache if they are declared as task outputs in the workflow definition file. For more information, see Call caching and Creating a run cache in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runcache.with_raw_response.create_run_cache()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRunCacheResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRunCacheErrorBody
```

**Async**

```python
result = await async_client.runcache.with_raw_response.create_run_cache()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRunCacheResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRunCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RunCacheRequest](amazon_healthomics/models/run_cache_request.py) \| [RunCacheRequestDict](amazon_healthomics/models/run_cache_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateRunCacheResponse](amazon_healthomics/models/create_run_cache_response.py), [CreateRunCacheErrorBody](amazon_healthomics/errors/create_run_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRunCacheResponse](amazon_healthomics/models/create_run_cache_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRunCacheErrorBody](amazon_healthomics/errors/create_run_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_run_cache(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRunCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a run cache and returns a response with no body if the operation is successful. This action removes the cache metadata stored in the service account, but does not delete the data in Amazon S3. You can access the cache data in Amazon S3, for inspection or to troubleshoot issues. You can remove old cache data using standard S3 Delete operations. For more information, see Deleting a run cache in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runcache.with_raw_response.delete_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunCacheErrorBody
```

**Async**

```python
result = await async_client.runcache.with_raw_response.delete_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Run cache identifier for the cache you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteRunCacheErrorBody](amazon_healthomics/errors/delete_run_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRunCacheErrorBody](amazon_healthomics/errors/delete_run_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_run_cache(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRunCacheResponse, GetRunCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about the specified run cache using its ID. For more information, see Call caching for Amazon Web Services HealthOmics runs in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runcache.with_raw_response.get_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunCacheResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunCacheErrorBody
```

**Async**

```python
result = await async_client.runcache.with_raw_response.get_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRunCacheResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The identifier of the run cache to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetRunCacheResponse](amazon_healthomics/models/get_run_cache_response.py), [GetRunCacheErrorBody](amazon_healthomics/errors/get_run_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRunCacheResponse](amazon_healthomics/models/get_run_cache_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRunCacheErrorBody](amazon_healthomics/errors/get_run_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_run_caches(*, max_results: int | None = None, starting_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRunCachesResponse, ListRunCachesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of your run caches and the metadata for each cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runcache.with_raw_response.list_run_caches()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunCachesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunCachesErrorBody
```

**Async**

```python
result = await async_client.runcache.with_raw_response.list_run_caches()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRunCachesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunCachesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Optional pagination token returned from a prior call to the ListRunCaches API operation.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListRunCachesResponse](amazon_healthomics/models/list_run_caches_response.py), [ListRunCachesErrorBody](amazon_healthomics/errors/list_run_caches_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRunCachesResponse](amazon_healthomics/models/list_run_caches_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRunCachesErrorBody](amazon_healthomics/errors/list_run_caches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_run_cache(id_: str, *, body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateRunCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a run cache using its ID and returns a response with no body if the operation is successful. You can update the run cache description, name, or the default run cache behavior with CACHE_ON_FAILURE or CACHE_ALWAYS. To confirm that your run cache settings have been properly updated, use the GetRunCache API operation. For more information, see How call caching works in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runcache.with_raw_response.update_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRunCacheErrorBody
```

**Async**

```python
result = await async_client.runcache.with_raw_response.update_run_cache("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRunCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The identifier of the run cache you want to update. |
| <code>body</code> | <code>[RunCacheRequestUpdateRunCache](amazon_healthomics/models/run_cache_request_update_run_cache.py) \| [RunCacheRequestUpdateRunCacheDict](amazon_healthomics/models/run_cache_request_update_run_cache.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [UpdateRunCacheErrorBody](amazon_healthomics/errors/update_run_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRunCacheErrorBody](amazon_healthomics/errors/update_run_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## S3Accesspolicy

> Source: [S3Accesspolicy](amazon_healthomics/apis/s3_accesspolicy.py)

<details>
<summary><code>def delete_s3_access_policy(s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteS3AccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an access policy for the specified store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.s3_accesspolicy.with_raw_response.delete_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteS3AccessPolicyErrorBody
```

**Async**

```python
result = await async_client.s3_accesspolicy.with_raw_response.delete_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteS3AccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>s3_access_point_arn</code> | <code>str</code> | The S3 access point ARN that has the access policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteS3AccessPolicyErrorBody](amazon_healthomics/errors/delete_s3_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteS3AccessPolicyErrorBody](amazon_healthomics/errors/delete_s3_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_s3_access_policy(s3_access_point_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetS3AccessPolicyResponse, GetS3AccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an access policy on a given store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.s3_accesspolicy.with_raw_response.get_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetS3AccessPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetS3AccessPolicyErrorBody
```

**Async**

```python
result = await async_client.s3_accesspolicy.with_raw_response.get_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetS3AccessPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetS3AccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>s3_access_point_arn</code> | <code>str</code> | The S3 access point ARN that has the access policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetS3AccessPolicyResponse](amazon_healthomics/models/get_s3_access_policy_response.py), [GetS3AccessPolicyErrorBody](amazon_healthomics/errors/get_s3_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetS3AccessPolicyResponse](amazon_healthomics/models/get_s3_access_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetS3AccessPolicyErrorBody](amazon_healthomics/errors/get_s3_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_s3_access_policy(s3_access_point_arn: str, *, body: S3AccesspolicyRequest | S3AccesspolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutS3AccessPolicyResponse, PutS3AccessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an access policy to the specified store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.s3_accesspolicy.with_raw_response.put_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutS3AccessPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutS3AccessPolicyErrorBody
```

**Async**

```python
result = await async_client.s3_accesspolicy.with_raw_response.put_s3_access_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutS3AccessPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutS3AccessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>s3_access_point_arn</code> | <code>str</code> | The S3 access point ARN where you want to put the access policy. |
| <code>body</code> | <code>[S3AccesspolicyRequest](amazon_healthomics/models/s3_accesspolicy_request.py) \| [S3AccesspolicyRequestDict](amazon_healthomics/models/s3_accesspolicy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[PutS3AccessPolicyResponse](amazon_healthomics/models/put_s3_access_policy_response.py), [PutS3AccessPolicyErrorBody](amazon_healthomics/errors/put_s3_access_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutS3AccessPolicyResponse](amazon_healthomics/models/put_s3_access_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutS3AccessPolicyErrorBody](amazon_healthomics/errors/put_s3_access_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sequencestore

> Source: [Sequencestore](amazon_healthomics/apis/sequencestore.py)

<details>
<summary><code>def abort_multipart_read_set_upload(sequence_store_id: str, upload_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AbortMultipartReadSetUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a multipart read set upload into a sequence store and returns a response with no body if the operation is successful. To confirm that a multipart read set upload has been stopped, use the ListMultipartReadSetUploads API operation to view all active multipart read set uploads.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.abort_multipart_read_set_upload(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AbortMultipartReadSetUploadErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.abort_multipart_read_set_upload(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AbortMultipartReadSetUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The sequence store ID for the store involved in the multipart upload. |
| <code>upload_id</code> | <code>str</code> | The ID for the multipart upload. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [AbortMultipartReadSetUploadErrorBody](amazon_healthomics/errors/abort_multipart_read_set_upload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AbortMultipartReadSetUploadErrorBody](amazon_healthomics/errors/abort_multipart_read_set_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_read_set(sequence_store_id: str, *, body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteReadSetResponse, BatchDeleteReadSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more read sets. If the operation is successful, it returns a response with no body. If there is an error with deleting one of the read sets, the operation returns an error list. If the operation successfully deletes only a subset of files, it will return an error list for the remaining files that fail to be deleted. There is a limit of 100 read sets that can be deleted in each BatchDeleteReadSet API call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.batch_delete_read_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteReadSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteReadSetErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.batch_delete_read_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteReadSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteReadSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The read sets' sequence store ID. |
| <code>body</code> | <code>[SequencestoreReadsetBatchDeleteRequest](amazon_healthomics/models/sequencestore_readset_batch_delete_request.py) \| [SequencestoreReadsetBatchDeleteRequestDict](amazon_healthomics/models/sequencestore_readset_batch_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[BatchDeleteReadSetResponse](amazon_healthomics/models/batch_delete_read_set_response.py), [BatchDeleteReadSetErrorBody](amazon_healthomics/errors/batch_delete_read_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteReadSetResponse](amazon_healthomics/models/batch_delete_read_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteReadSetErrorBody](amazon_healthomics/errors/batch_delete_read_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def complete_multipart_read_set_upload(sequence_store_id: str, upload_id: str, *, body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CompleteMultipartReadSetUploadResponse, CompleteMultipartReadSetUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Completes a multipart read set upload into a sequence store after you have initiated the upload process with CreateMultipartReadSetUpload and uploaded all read set parts using UploadReadSetPart. You must specify the parts you uploaded using the parts parameter. If the operation is successful, it returns the read set ID(s) of the uploaded read set(s). For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.complete_multipart_read_set_upload(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompleteMultipartReadSetUploadResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteMultipartReadSetUploadErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.complete_multipart_read_set_upload(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CompleteMultipartReadSetUploadResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteMultipartReadSetUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The sequence store ID for the store involved in the multipart upload. |
| <code>upload_id</code> | <code>str</code> | The ID for the multipart upload. |
| <code>body</code> | <code>[SequencestoreUploadCompleteRequest](amazon_healthomics/models/sequencestore_upload_complete_request.py) \| [SequencestoreUploadCompleteRequestDict](amazon_healthomics/models/sequencestore_upload_complete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CompleteMultipartReadSetUploadResponse](amazon_healthomics/models/complete_multipart_read_set_upload_response.py), [CompleteMultipartReadSetUploadErrorBody](amazon_healthomics/errors/complete_multipart_read_set_upload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CompleteMultipartReadSetUploadResponse](amazon_healthomics/models/complete_multipart_read_set_upload_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CompleteMultipartReadSetUploadErrorBody](amazon_healthomics/errors/complete_multipart_read_set_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_multipart_read_set_upload(sequence_store_id: str, *, body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMultipartReadSetUploadResponse, CreateMultipartReadSetUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a multipart read set upload for uploading partitioned source files into a sequence store. You can directly import source files from an EC2 instance and other local compute, or from an S3 bucket. To separate these source files into parts, use the split operation. Each part cannot be larger than 100 MB. If the operation is successful, it provides an uploadId which is required by the UploadReadSetPart API operation to upload parts into a sequence store. To continue uploading a multipart read set into your sequence store, you must use the UploadReadSetPart API operation to upload each part individually following the steps below: Specify the uploadId obtained from the previous call to CreateMultipartReadSetUpload. Upload parts for that uploadId. When you have finished uploading parts, use the CompleteMultipartReadSetUpload API to complete the multipart read set upload and to retrieve the final read set IDs in the response. To learn more about creating parts and the split operation, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.create_multipart_read_set_upload("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMultipartReadSetUploadResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMultipartReadSetUploadErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.create_multipart_read_set_upload("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMultipartReadSetUploadResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMultipartReadSetUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The sequence store ID for the store that is the destination of the multipart uploads. |
| <code>body</code> | <code>[SequencestoreUploadRequest](amazon_healthomics/models/sequencestore_upload_request.py) \| [SequencestoreUploadRequestDict](amazon_healthomics/models/sequencestore_upload_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateMultipartReadSetUploadResponse](amazon_healthomics/models/create_multipart_read_set_upload_response.py), [CreateMultipartReadSetUploadErrorBody](amazon_healthomics/errors/create_multipart_read_set_upload_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMultipartReadSetUploadResponse](amazon_healthomics/models/create_multipart_read_set_upload_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMultipartReadSetUploadErrorBody](amazon_healthomics/errors/create_multipart_read_set_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sequence_store(*, body: SequencestoreRequest | SequencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is not required. You can create multiple sequence stores per region per account. The following are optional parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3 access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.create_sequence_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSequenceStoreErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.create_sequence_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSequenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SequencestoreRequest](amazon_healthomics/models/sequencestore_request.py) \| [SequencestoreRequestDict](amazon_healthomics/models/sequencestore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateSequenceStoreResponse](amazon_healthomics/models/create_sequence_store_response.py), [CreateSequenceStoreErrorBody](amazon_healthomics/errors/create_sequence_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSequenceStoreResponse](amazon_healthomics/models/create_sequence_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSequenceStoreErrorBody](amazon_healthomics/errors/create_sequence_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_sequence_store(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSequenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a sequence store and returns a response with no body if the operation is successful. You can only delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags associated with the store are also deleted. For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.delete_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSequenceStoreErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.delete_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSequenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The sequence store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSequenceStoreErrorBody](amazon_healthomics/errors/delete_sequence_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSequenceStoreErrorBody](amazon_healthomics/errors/delete_sequence_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_read_set(id_: str, sequence_store_id: str, part_number: int, *, file: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReadSetResponse, GetReadSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information from parts of a read set and returns the read set in the same format that it was uploaded. You must have read sets uploaded to your sequence store in order to run this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_read_set("some example string", "some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_read_set(
    "some example string", "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The read set's ID. |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>part_number</code> | <code>int</code> | The part number to retrieve. |
| <code>file</code> | <code>str \| None</code> | The file to retrieve.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReadSetResponse](amazon_healthomics/models/get_read_set_response.py), [GetReadSetErrorBody](amazon_healthomics/errors/get_read_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReadSetResponse](amazon_healthomics/models/get_read_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReadSetErrorBody](amazon_healthomics/errors/get_read_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 416 | <code>[RangeNotSatisfiableException](amazon_healthomics/models/range_not_satisfiable_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_read_set_activation_job(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReadSetActivationJobResponse, GetReadSetActivationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about the status of a read set activation job in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_read_set_activation_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetActivationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetActivationJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_read_set_activation_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetActivationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetActivationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The job's ID. |
| <code>sequence_store_id</code> | <code>str</code> | The job's sequence store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReadSetActivationJobResponse](amazon_healthomics/models/get_read_set_activation_job_response.py), [GetReadSetActivationJobErrorBody](amazon_healthomics/errors/get_read_set_activation_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReadSetActivationJobResponse](amazon_healthomics/models/get_read_set_activation_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReadSetActivationJobErrorBody](amazon_healthomics/errors/get_read_set_activation_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_read_set_export_job(sequence_store_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReadSetExportJobResponse, GetReadSetExportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves status information about a read set export job and returns the data in JSON format. Use this operation to actively monitor the progress of an export job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_read_set_export_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetExportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetExportJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_read_set_export_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetExportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetExportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The job's sequence store ID. |
| <code>id_</code> | <code>str</code> | The job's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReadSetExportJobResponse](amazon_healthomics/models/get_read_set_export_job_response.py), [GetReadSetExportJobErrorBody](amazon_healthomics/errors/get_read_set_export_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReadSetExportJobResponse](amazon_healthomics/models/get_read_set_export_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReadSetExportJobErrorBody](amazon_healthomics/errors/get_read_set_export_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_read_set_import_job(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReadSetImportJobResponse, GetReadSetImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed and status information about a read set import job and returns the data in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_read_set_import_job("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetImportJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_read_set_import_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The job's ID. |
| <code>sequence_store_id</code> | <code>str</code> | The job's sequence store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReadSetImportJobResponse](amazon_healthomics/models/get_read_set_import_job_response.py), [GetReadSetImportJobErrorBody](amazon_healthomics/errors/get_read_set_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReadSetImportJobResponse](amazon_healthomics/models/get_read_set_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReadSetImportJobErrorBody](amazon_healthomics/errors/get_read_set_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_read_set_metadata(id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetReadSetMetadataResponse, GetReadSetMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for a read set from a sequence store in JSON format. This operation does not return tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_read_set_metadata("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetMetadataErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_read_set_metadata(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetReadSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReadSetMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The read set's ID. |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetReadSetMetadataResponse](amazon_healthomics/models/get_read_set_metadata_response.py), [GetReadSetMetadataErrorBody](amazon_healthomics/errors/get_read_set_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetReadSetMetadataResponse](amazon_healthomics/models/get_read_set_metadata_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetReadSetMetadataErrorBody](amazon_healthomics/errors/get_read_set_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sequence_store(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSequenceStoreResponse, GetSequenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata for a sequence store using its ID and returns it in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.get_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSequenceStoreErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.get_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSequenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetSequenceStoreResponse](amazon_healthomics/models/get_sequence_store_response.py), [GetSequenceStoreErrorBody](amazon_healthomics/errors/get_sequence_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSequenceStoreResponse](amazon_healthomics/models/get_sequence_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSequenceStoreErrorBody](amazon_healthomics/errors/get_sequence_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_multipart_read_set_uploads(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMultipartReadSetUploadsResponse, ListMultipartReadSetUploadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists in-progress multipart read set uploads for a sequence store and returns it in a JSON formatted output. Multipart read set uploads are initiated by the CreateMultipartReadSetUploads API operation. This operation returns a response with no body when the upload is complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_multipart_read_set_uploads("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMultipartReadSetUploadsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMultipartReadSetUploadsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_multipart_read_set_uploads("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMultipartReadSetUploadsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMultipartReadSetUploadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The Sequence Store ID used for the multipart uploads. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of multipart uploads returned in a page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListMultipartReadSetUploadsResponse](amazon_healthomics/models/list_multipart_read_set_uploads_response.py), [ListMultipartReadSetUploadsErrorBody](amazon_healthomics/errors/list_multipart_read_set_uploads_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMultipartReadSetUploadsResponse](amazon_healthomics/models/list_multipart_read_set_uploads_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMultipartReadSetUploadsErrorBody](amazon_healthomics/errors/list_multipart_read_set_uploads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_read_set_activation_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReadSetActivationJobsResponse, ListReadSetActivationJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of read set activation jobs and returns the metadata in a JSON formatted output. To extract metadata from a read set activation job, use the GetReadSetActivationJob API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_read_set_activation_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetActivationJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetActivationJobsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_read_set_activation_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetActivationJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetActivationJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of read set activation jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoreActivationjobsRequest](amazon_healthomics/models/sequencestore_activationjobs_request.py) \| [SequencestoreActivationjobsRequestDict](amazon_healthomics/models/sequencestore_activationjobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReadSetActivationJobsResponse](amazon_healthomics/models/list_read_set_activation_jobs_response.py), [ListReadSetActivationJobsErrorBody](amazon_healthomics/errors/list_read_set_activation_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReadSetActivationJobsResponse](amazon_healthomics/models/list_read_set_activation_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReadSetActivationJobsErrorBody](amazon_healthomics/errors/list_read_set_activation_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_read_set_export_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReadSetExportJobsResponse, ListReadSetExportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of read set export jobs in a JSON formatted response. This API operation is used to check the status of a read set export job initiated by the StartReadSetExportJob API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_read_set_export_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetExportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetExportJobsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_read_set_export_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetExportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetExportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The jobs' sequence store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoreExportjobsRequest](amazon_healthomics/models/sequencestore_exportjobs_request.py) \| [SequencestoreExportjobsRequestDict](amazon_healthomics/models/sequencestore_exportjobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReadSetExportJobsResponse](amazon_healthomics/models/list_read_set_export_jobs_response.py), [ListReadSetExportJobsErrorBody](amazon_healthomics/errors/list_read_set_export_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReadSetExportJobsResponse](amazon_healthomics/models/list_read_set_export_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReadSetExportJobsErrorBody](amazon_healthomics/errors/list_read_set_export_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_read_set_import_jobs(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReadSetImportJobsResponse, ListReadSetImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of read set import jobs and returns the data in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_read_set_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetImportJobsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_read_set_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The jobs' sequence store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of jobs to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoreImportjobsRequest](amazon_healthomics/models/sequencestore_importjobs_request.py) \| [SequencestoreImportjobsRequestDict](amazon_healthomics/models/sequencestore_importjobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReadSetImportJobsResponse](amazon_healthomics/models/list_read_set_import_jobs_response.py), [ListReadSetImportJobsErrorBody](amazon_healthomics/errors/list_read_set_import_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReadSetImportJobsResponse](amazon_healthomics/models/list_read_set_import_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReadSetImportJobsErrorBody](amazon_healthomics/errors/list_read_set_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_read_set_upload_parts(sequence_store_id: str, upload_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReadSetUploadPartsResponse, ListReadSetUploadPartsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all parts in a multipart read set upload for a sequence store and returns the metadata in a JSON formatted output.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_read_set_upload_parts("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetUploadPartsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetUploadPartsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_read_set_upload_parts(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetUploadPartsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetUploadPartsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The Sequence Store ID used for the multipart uploads. |
| <code>upload_id</code> | <code>str</code> | The ID for the initiated multipart upload. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of read set upload parts returned in a page.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoreUploadPartsRequest](amazon_healthomics/models/sequencestore_upload_parts_request.py) \| [SequencestoreUploadPartsRequestDict](amazon_healthomics/models/sequencestore_upload_parts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReadSetUploadPartsResponse](amazon_healthomics/models/list_read_set_upload_parts_response.py), [ListReadSetUploadPartsErrorBody](amazon_healthomics/errors/list_read_set_upload_parts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReadSetUploadPartsResponse](amazon_healthomics/models/list_read_set_upload_parts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReadSetUploadPartsErrorBody](amazon_healthomics/errors/list_read_set_upload_parts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_read_sets(sequence_store_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListReadSetsResponse, ListReadSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of read sets from a sequence store ID and returns the metadata in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.list_read_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetsErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.list_read_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListReadSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReadSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The jobs' sequence store ID. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of read sets to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoreReadsetsRequest](amazon_healthomics/models/sequencestore_readsets_request.py) \| [SequencestoreReadsetsRequestDict](amazon_healthomics/models/sequencestore_readsets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListReadSetsResponse](amazon_healthomics/models/list_read_sets_response.py), [ListReadSetsErrorBody](amazon_healthomics/errors/list_read_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListReadSetsResponse](amazon_healthomics/models/list_read_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListReadSetsErrorBody](amazon_healthomics/errors/list_read_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_read_set_activation_job(sequence_store_id: str, *, body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartReadSetActivationJobResponse, StartReadSetActivationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates an archived read set and returns its metadata in a JSON formatted output. Amazon Web Services HealthOmics automatically archives unused read sets after 30 days. To monitor the status of your read set activation job, use the GetReadSetActivationJob operation. To learn more, see Activating read sets in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.start_read_set_activation_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetActivationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetActivationJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.start_read_set_activation_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetActivationJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetActivationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>body</code> | <code>[SequencestoreActivationjobRequest](amazon_healthomics/models/sequencestore_activationjob_request.py) \| [SequencestoreActivationjobRequestDict](amazon_healthomics/models/sequencestore_activationjob_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartReadSetActivationJobResponse](amazon_healthomics/models/start_read_set_activation_job_response.py), [StartReadSetActivationJobErrorBody](amazon_healthomics/errors/start_read_set_activation_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartReadSetActivationJobResponse](amazon_healthomics/models/start_read_set_activation_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartReadSetActivationJobErrorBody](amazon_healthomics/errors/start_read_set_activation_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_read_set_export_job(sequence_store_id: str, *, body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartReadSetExportJobResponse, StartReadSetExportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a read set export job. When the export job is finished, the read set is exported to an Amazon S3 bucket which can be retrieved using the GetReadSetExportJob API operation. To monitor the status of the export job, use the ListReadSetExportJobs API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.start_read_set_export_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetExportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetExportJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.start_read_set_export_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetExportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetExportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>body</code> | <code>[SequencestoreExportjobRequest](amazon_healthomics/models/sequencestore_exportjob_request.py) \| [SequencestoreExportjobRequestDict](amazon_healthomics/models/sequencestore_exportjob_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartReadSetExportJobResponse](amazon_healthomics/models/start_read_set_export_job_response.py), [StartReadSetExportJobErrorBody](amazon_healthomics/errors/start_read_set_export_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartReadSetExportJobResponse](amazon_healthomics/models/start_read_set_export_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartReadSetExportJobErrorBody](amazon_healthomics/errors/start_read_set_export_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_read_set_import_job(sequence_store_id: str, *, body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartReadSetImportJobResponse, StartReadSetImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a read set from the sequence store. Read set import jobs support a maximum of 100 read sets of different types. Monitor the progress of your read set import job by calling the GetReadSetImportJob API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.start_read_set_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetImportJobErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.start_read_set_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartReadSetImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReadSetImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The read set's sequence store ID. |
| <code>body</code> | <code>[SequencestoreImportjobRequest](amazon_healthomics/models/sequencestore_importjob_request.py) \| [SequencestoreImportjobRequestDict](amazon_healthomics/models/sequencestore_importjob_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[StartReadSetImportJobResponse](amazon_healthomics/models/start_read_set_import_job_response.py), [StartReadSetImportJobErrorBody](amazon_healthomics/errors/start_read_set_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartReadSetImportJobResponse](amazon_healthomics/models/start_read_set_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartReadSetImportJobErrorBody](amazon_healthomics/errors/start_read_set_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_read_set_part(sequence_store_id: str, upload_id: str, part_source: str, part_number: int, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UploadReadSetPartResponse, UploadReadSetPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads a specific part of a read set into a sequence store. When you a upload a read set part with a part number that already exists, the new part replaces the existing one. This operation returns a JSON formatted response containing a string identifier that is used to confirm that parts are being added to the intended upload. For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestore.with_raw_response.upload_read_set_part(
    "some example string", "some example string", "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UploadReadSetPartResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadReadSetPartErrorBody
```

**Async**

```python
result = await async_client.sequencestore.with_raw_response.upload_read_set_part(
    "some example string", "some example string", "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UploadReadSetPartResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadReadSetPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sequence_store_id</code> | <code>str</code> | The Sequence Store ID used for the multipart upload. |
| <code>upload_id</code> | <code>str</code> | The ID for the initiated multipart upload. |
| <code>part_source</code> | <code>str</code> | The source file for an upload part. |
| <code>part_number</code> | <code>int</code> | The number of the part being uploaded. |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UploadReadSetPartResponse](amazon_healthomics/models/upload_read_set_part_response.py), [UploadReadSetPartErrorBody](amazon_healthomics/errors/upload_read_set_part_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UploadReadSetPartResponse](amazon_healthomics/models/upload_read_set_part_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UploadReadSetPartErrorBody](amazon_healthomics/errors/upload_read_set_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 405 | <code>[NotSupportedOperationException](amazon_healthomics/models/not_supported_operation_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sequencestores

> Source: [Sequencestores](amazon_healthomics/apis/sequencestores.py)

<details>
<summary><code>def create_sequence_store2(*, body: SequencestoreRequest | SequencestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is not required. You can create multiple sequence stores per region per account. The following are optional parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3 access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestores.with_raw_response.create_sequence_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSequenceStore2ErrorBody
```

**Async**

```python
result = await async_client.sequencestores.with_raw_response.create_sequence_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSequenceStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SequencestoreRequest](amazon_healthomics/models/sequencestore_request.py) \| [SequencestoreRequestDict](amazon_healthomics/models/sequencestore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateSequenceStoreResponse](amazon_healthomics/models/create_sequence_store_response.py), [CreateSequenceStore2ErrorBody](amazon_healthomics/errors/create_sequence_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSequenceStoreResponse](amazon_healthomics/models/create_sequence_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSequenceStore2ErrorBody](amazon_healthomics/errors/create_sequence_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_sequence_store2(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSequenceStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a sequence store and returns a response with no body if the operation is successful. You can only delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags associated with the store are also deleted. For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestores.with_raw_response.delete_sequence_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSequenceStore2ErrorBody
```

**Async**

```python
result = await async_client.sequencestores.with_raw_response.delete_sequence_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSequenceStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The sequence store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSequenceStore2ErrorBody](amazon_healthomics/errors/delete_sequence_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSequenceStore2ErrorBody](amazon_healthomics/errors/delete_sequence_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sequence_store2(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSequenceStoreResponse, GetSequenceStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata for a sequence store using its ID and returns it in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestores.with_raw_response.get_sequence_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSequenceStore2ErrorBody
```

**Async**

```python
result = await async_client.sequencestores.with_raw_response.get_sequence_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSequenceStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The store's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetSequenceStoreResponse](amazon_healthomics/models/get_sequence_store_response.py), [GetSequenceStore2ErrorBody](amazon_healthomics/errors/get_sequence_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSequenceStoreResponse](amazon_healthomics/models/get_sequence_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSequenceStore2ErrorBody](amazon_healthomics/errors/get_sequence_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sequence_stores(*, max_results: int | None = None, next_token: str | None = None, body: SequencestoresRequest | SequencestoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSequenceStoresResponse, ListSequenceStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of sequence stores and returns each sequence store's metadata. For more information, see Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestores.with_raw_response.list_sequence_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSequenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSequenceStoresErrorBody
```

**Async**

```python
result = await async_client.sequencestores.with_raw_response.list_sequence_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSequenceStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSequenceStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of stores to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SequencestoresRequest](amazon_healthomics/models/sequencestores_request.py) \| [SequencestoresRequestDict](amazon_healthomics/models/sequencestores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListSequenceStoresResponse](amazon_healthomics/models/list_sequence_stores_response.py), [ListSequenceStoresErrorBody](amazon_healthomics/errors/list_sequence_stores_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSequenceStoresResponse](amazon_healthomics/models/list_sequence_stores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSequenceStoresErrorBody](amazon_healthomics/errors/list_sequence_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_sequence_store(id_: str, *, body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSequenceStoreResponse, UpdateSequenceStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update one or more parameters for the sequence store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sequencestores.with_raw_response.update_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSequenceStoreErrorBody
```

**Async**

```python
result = await async_client.sequencestores.with_raw_response.update_sequence_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSequenceStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSequenceStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the sequence store. |
| <code>body</code> | <code>[SequencestoreRequestUpdateSequenceStore](amazon_healthomics/models/sequencestore_request_update_sequence_store.py) \| [SequencestoreRequestUpdateSequenceStoreDict](amazon_healthomics/models/sequencestore_request_update_sequence_store.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateSequenceStoreResponse](amazon_healthomics/models/update_sequence_store_response.py), [UpdateSequenceStoreErrorBody](amazon_healthomics/errors/update_sequence_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSequenceStoreResponse](amazon_healthomics/models/update_sequence_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSequenceStoreErrorBody](amazon_healthomics/errors/update_sequence_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Share

> Source: [Share](amazon_healthomics/apis/share.py)

<details>
<summary><code>def accept_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptShareResponse, AcceptShareErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accept a resource share request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.share.with_raw_response.accept_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptShareErrorBody
```

**Async**

```python
result = await async_client.share.with_raw_response.accept_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>share_id</code> | <code>str</code> | The ID of the resource share. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[AcceptShareResponse](amazon_healthomics/models/accept_share_response.py), [AcceptShareErrorBody](amazon_healthomics/errors/accept_share_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptShareResponse](amazon_healthomics/models/accept_share_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptShareErrorBody](amazon_healthomics/errors/accept_share_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_share(*, body: ShareRequest | ShareRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateShareResponse, CreateShareErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a cross-account shared resource. The resource owner makes an offer to share the resource with the principal subscriber (an Amazon Web Services user with a different account than the resource owner). The following resources support cross-account sharing: HealthOmics variant stores HealthOmics annotation stores Private workflows

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.share.with_raw_response.create_share()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateShareErrorBody
```

**Async**

```python
result = await async_client.share.with_raw_response.create_share()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ShareRequest](amazon_healthomics/models/share_request.py) \| [ShareRequestDict](amazon_healthomics/models/share_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateShareResponse](amazon_healthomics/models/create_share_response.py), [CreateShareErrorBody](amazon_healthomics/errors/create_share_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateShareResponse](amazon_healthomics/models/create_share_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateShareErrorBody](amazon_healthomics/errors/create_share_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteShareResponse, DeleteShareErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource share. If you are the resource owner, the subscriber will no longer have access to the shared resource. If you are the subscriber, this operation deletes your access to the share.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.share.with_raw_response.delete_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteShareErrorBody
```

**Async**

```python
result = await async_client.share.with_raw_response.delete_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>share_id</code> | <code>str</code> | The ID for the resource share to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteShareResponse](amazon_healthomics/models/delete_share_response.py), [DeleteShareErrorBody](amazon_healthomics/errors/delete_share_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteShareResponse](amazon_healthomics/models/delete_share_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteShareErrorBody](amazon_healthomics/errors/delete_share_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_share(share_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetShareResponse, GetShareErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for the specified resource share.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.share.with_raw_response.get_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShareErrorBody
```

**Async**

```python
result = await async_client.share.with_raw_response.get_share("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetShareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShareErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>share_id</code> | <code>str</code> | The ID of the share. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetShareResponse](amazon_healthomics/models/get_share_response.py), [GetShareErrorBody](amazon_healthomics/errors/get_share_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetShareResponse](amazon_healthomics/models/get_share_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetShareErrorBody](amazon_healthomics/errors/get_share_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_shares2(*, next_token: str | None = None, max_results: int | None = None, body: SharesRequest | SharesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSharesResponse, ListShares2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific subset of the shares.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.share.with_raw_response.list_shares2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSharesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListShares2ErrorBody
```

**Async**

```python
result = await async_client.share.with_raw_response.list_shares2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSharesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListShares2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to get the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of shares to return in one page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SharesRequest](amazon_healthomics/models/shares_request.py) \| [SharesRequestDict](amazon_healthomics/models/shares_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListSharesResponse](amazon_healthomics/models/list_shares_response.py), [ListShares2ErrorBody](amazon_healthomics/errors/list_shares2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSharesResponse](amazon_healthomics/models/list_shares_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListShares2ErrorBody](amazon_healthomics/errors/list_shares2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_healthomics/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of tags for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource's ARN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListTagsForResourceResponse](amazon_healthomics/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_healthomics/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_healthomics/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_healthomics/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource's ARN. |
| <code>body</code> | <code>[TagsRequest](amazon_healthomics/models/tags_request.py) \| [TagsRequestDict](amazon_healthomics/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_healthomics/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_healthomics/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource's ARN. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Keys of tags to remove. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_healthomics/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_healthomics/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VariantStore

> Source: [VariantStore](amazon_healthomics/apis/variant_store.py)

<details>
<summary><code>def create_variant_store(*, body: VariantStoreRequest | VariantStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVariantStoreResponse, CreateVariantStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Creates a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_store.with_raw_response.create_variant_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariantStoreErrorBody
```

**Async**

```python
result = await async_client.variant_store.with_raw_response.create_variant_store()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariantStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VariantStoreRequest](amazon_healthomics/models/variant_store_request.py) \| [VariantStoreRequestDict](amazon_healthomics/models/variant_store_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateVariantStoreResponse](amazon_healthomics/models/create_variant_store_response.py), [CreateVariantStoreErrorBody](amazon_healthomics/errors/create_variant_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVariantStoreResponse](amazon_healthomics/models/create_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVariantStoreErrorBody](amazon_healthomics/errors/create_variant_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_variant_store(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteVariantStoreResponse, DeleteVariantStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Deletes a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_store.with_raw_response.delete_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariantStoreErrorBody
```

**Async**

```python
result = await async_client.variant_store.with_raw_response.delete_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariantStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>force</code> | <code>str \| None</code> | Whether to force deletion.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteVariantStoreResponse](amazon_healthomics/models/delete_variant_store_response.py), [DeleteVariantStoreErrorBody](amazon_healthomics/errors/delete_variant_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteVariantStoreResponse](amazon_healthomics/models/delete_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVariantStoreErrorBody](amazon_healthomics/errors/delete_variant_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_variant_store(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVariantStoreResponse, GetVariantStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_store.with_raw_response.get_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantStoreErrorBody
```

**Async**

```python
result = await async_client.variant_store.with_raw_response.get_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetVariantStoreResponse](amazon_healthomics/models/get_variant_store_response.py), [GetVariantStoreErrorBody](amazon_healthomics/errors/get_variant_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVariantStoreResponse](amazon_healthomics/models/get_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVariantStoreErrorBody](amazon_healthomics/errors/get_variant_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_variant_store(name: str, *, body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVariantStoreResponse, UpdateVariantStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Updates a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_store.with_raw_response.update_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariantStoreErrorBody
```

**Async**

```python
result = await async_client.variant_store.with_raw_response.update_variant_store("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariantStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A name for the store. |
| <code>body</code> | <code>[VariantStoreRequestUpdateVariantStore](amazon_healthomics/models/variant_store_request_update_variant_store.py) \| [VariantStoreRequestUpdateVariantStoreDict](amazon_healthomics/models/variant_store_request_update_variant_store.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateVariantStoreResponse](amazon_healthomics/models/update_variant_store_response.py), [UpdateVariantStoreErrorBody](amazon_healthomics/errors/update_variant_store_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVariantStoreResponse](amazon_healthomics/models/update_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVariantStoreErrorBody](amazon_healthomics/errors/update_variant_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VariantStores

> Source: [VariantStores](amazon_healthomics/apis/variant_stores.py)

<details>
<summary><code>def create_variant_store2(*, body: VariantStoreRequest | VariantStoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVariantStoreResponse, CreateVariantStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Creates a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_stores.with_raw_response.create_variant_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariantStore2ErrorBody
```

**Async**

```python
result = await async_client.variant_stores.with_raw_response.create_variant_store2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariantStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VariantStoreRequest](amazon_healthomics/models/variant_store_request.py) \| [VariantStoreRequestDict](amazon_healthomics/models/variant_store_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateVariantStoreResponse](amazon_healthomics/models/create_variant_store_response.py), [CreateVariantStore2ErrorBody](amazon_healthomics/errors/create_variant_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVariantStoreResponse](amazon_healthomics/models/create_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVariantStore2ErrorBody](amazon_healthomics/errors/create_variant_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_variant_store2(name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteVariantStoreResponse, DeleteVariantStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Deletes a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_stores.with_raw_response.delete_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariantStore2ErrorBody
```

**Async**

```python
result = await async_client.variant_stores.with_raw_response.delete_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariantStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>force</code> | <code>str \| None</code> | Whether to force deletion.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteVariantStoreResponse](amazon_healthomics/models/delete_variant_store_response.py), [DeleteVariantStore2ErrorBody](amazon_healthomics/errors/delete_variant_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteVariantStoreResponse](amazon_healthomics/models/delete_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVariantStore2ErrorBody](amazon_healthomics/errors/delete_variant_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_variant_store2(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVariantStoreResponse, GetVariantStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Gets information about a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_stores.with_raw_response.get_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantStore2ErrorBody
```

**Async**

```python
result = await async_client.variant_stores.with_raw_response.get_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariantStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The store's name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetVariantStoreResponse](amazon_healthomics/models/get_variant_store_response.py), [GetVariantStore2ErrorBody](amazon_healthomics/errors/get_variant_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVariantStoreResponse](amazon_healthomics/models/get_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVariantStore2ErrorBody](amazon_healthomics/errors/get_variant_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_variant_stores(*, max_results: int | None = None, next_token: str | None = None, body: VariantStoresRequest | VariantStoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListVariantStoresResponse, ListVariantStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Retrieves a list of variant stores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_stores.with_raw_response.list_variant_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVariantStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVariantStoresErrorBody
```

**Async**

```python
result = await async_client.variant_stores.with_raw_response.list_variant_stores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListVariantStoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVariantStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of stores to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[VariantStoresRequest](amazon_healthomics/models/variant_stores_request.py) \| [VariantStoresRequestDict](amazon_healthomics/models/variant_stores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListVariantStoresResponse](amazon_healthomics/models/list_variant_stores_response.py), [ListVariantStoresErrorBody](amazon_healthomics/errors/list_variant_stores_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListVariantStoresResponse](amazon_healthomics/models/list_variant_stores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListVariantStoresErrorBody](amazon_healthomics/errors/list_variant_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_variant_store2(name: str, *, body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVariantStoreResponse, UpdateVariantStore2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see Amazon Web Services HealthOmics variant store and annotation store availability change. Updates a variant store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variant_stores.with_raw_response.update_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariantStore2ErrorBody
```

**Async**

```python
result = await async_client.variant_stores.with_raw_response.update_variant_store2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVariantStoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariantStore2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A name for the store. |
| <code>body</code> | <code>[VariantStoreRequestUpdateVariantStore](amazon_healthomics/models/variant_store_request_update_variant_store.py) \| [VariantStoreRequestUpdateVariantStoreDict](amazon_healthomics/models/variant_store_request_update_variant_store.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateVariantStoreResponse](amazon_healthomics/models/update_variant_store_response.py), [UpdateVariantStore2ErrorBody](amazon_healthomics/errors/update_variant_store2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVariantStoreResponse](amazon_healthomics/models/update_variant_store_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVariantStore2ErrorBody](amazon_healthomics/errors/update_variant_store2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Version

> Source: [Version](amazon_healthomics/apis/version.py)

<details>
<summary><code>def create_annotation_store_version(name: str, *, body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAnnotationStoreVersionResponse, CreateAnnotationStoreVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.create_annotation_store_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStoreVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.create_annotation_store_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnnotationStoreVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of an annotation store version from which versions are being created. |
| <code>body</code> | <code>[AnnotationStoreVersionRequest](amazon_healthomics/models/annotation_store_version_request.py) \| [AnnotationStoreVersionRequestDict](amazon_healthomics/models/annotation_store_version_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateAnnotationStoreVersionResponse](amazon_healthomics/models/create_annotation_store_version_response.py), [CreateAnnotationStoreVersionErrorBody](amazon_healthomics/errors/create_annotation_store_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAnnotationStoreVersionResponse](amazon_healthomics/models/create_annotation_store_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAnnotationStoreVersionErrorBody](amazon_healthomics/errors/create_annotation_store_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_workflow_version(workflow_id: str, *, body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkflowVersionResponse, CreateWorkflowVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new workflow version for the workflow that you specify with the workflowId parameter. When you create a new version of a workflow, you need to specify the configuration for the new version. It doesn't inherit any configuration values from the workflow. Provide a version name that is unique for this workflow. You cannot change the name after HealthOmics creates the version. Don't include any personally identifiable information (PII) in the version name. Version names appear in the workflow version ARN. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.create_workflow_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.create_workflow_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The ID of the workflow where you are creating the new version. The workflowId is not the UUID. |
| <code>body</code> | <code>[WorkflowVersionRequest](amazon_healthomics/models/workflow_version_request.py) \| [WorkflowVersionRequestDict](amazon_healthomics/models/workflow_version_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateWorkflowVersionResponse](amazon_healthomics/models/create_workflow_version_response.py), [CreateWorkflowVersionErrorBody](amazon_healthomics/errors/create_workflow_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkflowVersionResponse](amazon_healthomics/models/create_workflow_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkflowVersionErrorBody](amazon_healthomics/errors/create_workflow_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_annotation_store_versions2(name: str, *, force: str | None = None, body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or multiple versions of an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.delete_annotation_store_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreVersions2ErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.delete_annotation_store_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnnotationStoreVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the annotation store from which versions are being deleted. |
| <code>force</code> | <code>str \| None</code> | Forces the deletion of an annotation store version when imports are in-progress..<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AnnotationStoreVersionsDeleteRequest](amazon_healthomics/models/annotation_store_versions_delete_request.py) \| [AnnotationStoreVersionsDeleteRequestDict](amazon_healthomics/models/annotation_store_versions_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[DeleteAnnotationStoreVersionsResponse](amazon_healthomics/models/delete_annotation_store_versions_response.py), [DeleteAnnotationStoreVersions2ErrorBody](amazon_healthomics/errors/delete_annotation_store_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteAnnotationStoreVersionsResponse](amazon_healthomics/models/delete_annotation_store_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAnnotationStoreVersions2ErrorBody](amazon_healthomics/errors/delete_annotation_store_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workflow_version(workflow_id: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteWorkflowVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a workflow version. Deleting a workflow version doesn't affect any ongoing runs that are using the workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.delete_workflow_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.delete_workflow_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The workflow's ID. |
| <code>version_name</code> | <code>str</code> | The workflow version name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteWorkflowVersionErrorBody](amazon_healthomics/errors/delete_workflow_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkflowVersionErrorBody](amazon_healthomics/errors/delete_workflow_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_annotation_store_version(name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAnnotationStoreVersionResponse, GetAnnotationStoreVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the metadata for an annotation store version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.get_annotation_store_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStoreVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.get_annotation_store_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnnotationStoreVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name given to an annotation store version to distinguish it from others. |
| <code>version_name</code> | <code>str</code> | The name given to an annotation store version to distinguish it from others. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetAnnotationStoreVersionResponse](amazon_healthomics/models/get_annotation_store_version_response.py), [GetAnnotationStoreVersionErrorBody](amazon_healthomics/errors/get_annotation_store_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAnnotationStoreVersionResponse](amazon_healthomics/models/get_annotation_store_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAnnotationStoreVersionErrorBody](amazon_healthomics/errors/get_annotation_store_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workflow_version(workflow_id: str, version_name: str, *, type_: str | None = None, export: list[str] | None = None, workflow_owner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowVersionResponse, GetWorkflowVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.get_workflow_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.get_workflow_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The workflow's ID. The workflowId is not the UUID. |
| <code>version_name</code> | <code>str</code> | The workflow version name. |
| <code>type_</code> | <code>str \| None</code> | The workflow's type.<br>**Default**: <code>None</code> |
| <code>export</code> | <code>list&#91;str&#93; \| None</code> | The export format for the workflow.<br>**Default**: <code>None</code> |
| <code>workflow_owner_id</code> | <code>str \| None</code> | The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetWorkflowVersionResponse](amazon_healthomics/models/get_workflow_version_response.py), [GetWorkflowVersionErrorBody](amazon_healthomics/errors/get_workflow_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowVersionResponse](amazon_healthomics/models/get_workflow_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowVersionErrorBody](amazon_healthomics/errors/get_workflow_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_annotation_store_versions2(name: str, *, max_results: int | None = None, next_token: str | None = None, body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of an annotation store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.list_annotation_store_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoreVersions2ErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.list_annotation_store_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAnnotationStoreVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAnnotationStoreVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of an annotation store. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of annotation store versions to return in one page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Specifies the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[AnnotationStoreVersionsRequest](amazon_healthomics/models/annotation_store_versions_request.py) \| [AnnotationStoreVersionsRequestDict](amazon_healthomics/models/annotation_store_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListAnnotationStoreVersionsResponse](amazon_healthomics/models/list_annotation_store_versions_response.py), [ListAnnotationStoreVersions2ErrorBody](amazon_healthomics/errors/list_annotation_store_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAnnotationStoreVersionsResponse](amazon_healthomics/models/list_annotation_store_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAnnotationStoreVersions2ErrorBody](amazon_healthomics/errors/list_annotation_store_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflow_versions(workflow_id: str, *, type_: str | None = None, workflow_owner_id: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowVersionsResponse, ListWorkflowVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the workflow versions for the specified workflow. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.list_workflow_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowVersionsErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.list_workflow_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The workflow's ID. The workflowId is not the UUID. |
| <code>type_</code> | <code>str \| None</code> | The workflow type.<br>**Default**: <code>None</code> |
| <code>workflow_owner_id</code> | <code>str \| None</code> | The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of workflows to return in one page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListWorkflowVersionsResponse](amazon_healthomics/models/list_workflow_versions_response.py), [ListWorkflowVersionsErrorBody](amazon_healthomics/errors/list_workflow_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowVersionsResponse](amazon_healthomics/models/list_workflow_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowVersionsErrorBody](amazon_healthomics/errors/list_workflow_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_annotation_store_version(name: str, version_name: str, *, body: AnnotationStoreVersionRequestUpdateAnnotationStoreVersion | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAnnotationStoreVersionResponse, UpdateAnnotationStoreVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description of an annotation store version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.update_annotation_store_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStoreVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.update_annotation_store_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAnnotationStoreVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnnotationStoreVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of an annotation store. |
| <code>version_name</code> | <code>str</code> | The name of an annotation store version. |
| <code>body</code> | <code>[AnnotationStoreVersionRequestUpdateAnnotationStoreVersion](amazon_healthomics/models/annotation_store_version_request_update_annotation_store_version.py) \| [AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict](amazon_healthomics/models/annotation_store_version_request_update_annotation_store_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[UpdateAnnotationStoreVersionResponse](amazon_healthomics/models/update_annotation_store_version_response.py), [UpdateAnnotationStoreVersionErrorBody](amazon_healthomics/errors/update_annotation_store_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAnnotationStoreVersionResponse](amazon_healthomics/models/update_annotation_store_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAnnotationStoreVersionErrorBody](amazon_healthomics/errors/update_annotation_store_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workflow_version(workflow_id: str, version_name: str, *, body: WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateWorkflowVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about the workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.version.with_raw_response.update_workflow_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkflowVersionErrorBody
```

**Async**

```python
result = await async_client.version.with_raw_response.update_workflow_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkflowVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The workflow's ID. The workflowId is not the UUID. |
| <code>version_name</code> | <code>str</code> | The name of the workflow version. |
| <code>body</code> | <code>[WorkflowVersionRequestUpdateWorkflowVersion](amazon_healthomics/models/workflow_version_request_update_workflow_version.py) \| [WorkflowVersionRequestUpdateWorkflowVersionDict](amazon_healthomics/models/workflow_version_request_update_workflow_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [UpdateWorkflowVersionErrorBody](amazon_healthomics/errors/update_workflow_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWorkflowVersionErrorBody](amazon_healthomics/errors/update_workflow_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workflow

> Source: [Workflow](amazon_healthomics/apis/workflow.py)

<details>
<summary><code>def create_workflow(*, body: WorkflowRequest | WorkflowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a private workflow. Before you create a private workflow, you must create and configure these required resources: Workflow definition file: A workflow definition file written in WDL, Nextflow, or CWL. The workflow definition specifies the inputs and outputs for runs that use the workflow. It also includes specifications for the runs and run tasks for your workflow, including compute and memory requirements. The workflow definition file must be in .zip format. For more information, see Workflow definition files in Amazon Web Services HealthOmics. You can use Amazon Q CLI to build and validate your workflow definition files in WDL, Nextflow, and CWL. For more information, see Example prompts for Amazon Q CLI and the Amazon Web Services HealthOmics Agentic generative AI tutorial on GitHub. (Optional) Parameter template file: A parameter template file written in JSON. Create the file to define the run parameters, or Amazon Web Services HealthOmics generates the parameter template for you. For more information, see Parameter template files for HealthOmics workflows. ECR container images: Create container images for the workflow in a private ECR repository, or synchronize images

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflow.with_raw_response.create_workflow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowErrorBody
```

**Async**

```python
result = await async_client.workflow.with_raw_response.create_workflow()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WorkflowRequest](amazon_healthomics/models/workflow_request.py) \| [WorkflowRequestDict](amazon_healthomics/models/workflow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[CreateWorkflowResponse](amazon_healthomics/models/create_workflow_response.py), [CreateWorkflowErrorBody](amazon_healthomics/errors/create_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkflowResponse](amazon_healthomics/models/create_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkflowErrorBody](amazon_healthomics/errors/create_workflow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workflow(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteWorkflowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a workflow by specifying its ID. This operation returns a response with no body if the deletion is successful. To verify that the workflow is deleted: Use ListWorkflows to confirm the workflow no longer appears in the list. Use GetWorkflow to verify the workflow cannot be found.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflow.with_raw_response.delete_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowErrorBody
```

**Async**

```python
result = await async_client.workflow.with_raw_response.delete_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The workflow's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [DeleteWorkflowErrorBody](amazon_healthomics/errors/delete_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkflowErrorBody](amazon_healthomics/errors/delete_workflow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workflow(id_: str, *, type_: str | None = None, export: list[str] | None = None, workflow_owner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all information about a workflow using its ID. If a workflow is shared with you, you cannot export the workflow. For more information about your workflow status, see Verify the workflow status in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflow.with_raw_response.get_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
```

**Async**

```python
result = await async_client.workflow.with_raw_response.get_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The workflow's ID. |
| <code>type_</code> | <code>str \| None</code> | The workflow's type.<br>**Default**: <code>None</code> |
| <code>export</code> | <code>list&#91;str&#93; \| None</code> | The export format for the workflow.<br>**Default**: <code>None</code> |
| <code>workflow_owner_id</code> | <code>str \| None</code> | The ID of the workflow owner.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[GetWorkflowResponse](amazon_healthomics/models/get_workflow_response.py), [GetWorkflowErrorBody](amazon_healthomics/errors/get_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowResponse](amazon_healthomics/models/get_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowErrorBody](amazon_healthomics/errors/get_workflow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflows(*, type_: str | None = None, name: str | None = None, starting_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of existing workflows. You can filter for specific workflows by their name and type. Using the type parameter, specify PRIVATE to retrieve a list of private workflows or specify READY2RUN for a list of all Ready2Run workflows. If you do not specify the type of workflow, this operation returns a list of existing workflows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflow.with_raw_response.list_workflows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
```

**Async**

```python
result = await async_client.workflow.with_raw_response.list_workflows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>str \| None</code> | Filter the list by workflow type.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | Filter the list by workflow name.<br>**Default**: <code>None</code> |
| <code>starting_token</code> | <code>str \| None</code> | Specify the pagination token from a previous request to retrieve the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of workflows to return in one page of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;[ListWorkflowsResponse](amazon_healthomics/models/list_workflows_response.py), [ListWorkflowsErrorBody](amazon_healthomics/errors/list_workflows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowsResponse](amazon_healthomics/models/list_workflows_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowsErrorBody](amazon_healthomics/errors/list_workflows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workflow(id_: str, *, body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UpdateWorkflowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about a workflow. You can update the following workflow information: Name Description Default storage type Default storage capacity (with workflow ID) This operation returns a response with no body if the operation is successful. You can check the workflow updates by calling the GetWorkflow API operation. For more information, see Update a private workflow in the Amazon Web Services HealthOmics User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflow.with_raw_response.update_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkflowErrorBody
```

**Async**

```python
result = await async_client.workflow.with_raw_response.update_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The workflow's ID. |
| <code>body</code> | <code>[WorkflowRequestUpdateWorkflow](amazon_healthomics/models/workflow_request_update_workflow.py) \| [WorkflowRequestUpdateWorkflowDict](amazon_healthomics/models/workflow_request_update_workflow.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthomics/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthomics/core/results.py)&#91;str, [UpdateWorkflowErrorBody](amazon_healthomics/errors/update_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UpdateWorkflowErrorBody](amazon_healthomics/errors/update_workflow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthomics/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthomics/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthomics/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthomics/models/resource_not_found_exception.py)</code> |
| 408 | <code>[RequestTimeoutException](amazon_healthomics/models/request_timeout_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthomics/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthomics/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthomics/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthomics/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

