from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_annotation_store2_error import (
    CreateAnnotationStore2ErrorBody,
    create_annotation_store2_error_mapper,
)
from ..errors.delete_annotation_store2_error import (
    DeleteAnnotationStore2ErrorBody,
    delete_annotation_store2_error_mapper,
)
from ..errors.get_annotation_store2_error import GetAnnotationStore2ErrorBody, get_annotation_store2_error_mapper
from ..errors.list_annotation_stores_error import ListAnnotationStoresErrorBody, list_annotation_stores_error_mapper
from ..errors.update_annotation_store2_error import (
    UpdateAnnotationStore2ErrorBody,
    update_annotation_store2_error_mapper,
)
from ..models.annotation_store_request import AnnotationStoreRequest, AnnotationStoreRequestDict
from ..models.annotation_store_request_update_annotation_store import (
    AnnotationStoreRequestUpdateAnnotationStore,
    AnnotationStoreRequestUpdateAnnotationStoreDict,
)
from ..models.annotation_stores_request import AnnotationStoresRequest, AnnotationStoresRequestDict
from ..models.create_annotation_store_response import CreateAnnotationStoreResponse
from ..models.delete_annotation_store_response import DeleteAnnotationStoreResponse
from ..models.get_annotation_store_response import GetAnnotationStoreResponse
from ..models.list_annotation_stores_response import ListAnnotationStoresResponse
from ..models.update_annotation_store_response import UpdateAnnotationStoreResponse
from ..server.server import Server


class AnnotationStores:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnnotationStoresWithRawResponse(client, server, auth)

    def create_annotation_store2(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates an annotation store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_annotation_store2(body=body, request_options=request_options))

    def delete_annotation_store2(
        self, name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes an annotation store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_annotation_store2(name, force=force, request_options=request_options)
        )

    def get_annotation_store2(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_annotation_store2(name, request_options=request_options))

    def list_annotation_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoresRequest | AnnotationStoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoresResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation stores.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_annotation_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def update_annotation_store2(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates an annotation store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_annotation_store2(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AnnotationStoresWithRawResponse:
        return self._with_raw_response


class AsyncAnnotationStores:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnnotationStoresWithRawResponse(client, server, auth)

    async def create_annotation_store2(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates an annotation store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_annotation_store2(body=body, request_options=request_options)
        )

    async def delete_annotation_store2(
        self, name: str, *, force: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes an annotation store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_annotation_store2(name, force=force, request_options=request_options)
        )

    async def get_annotation_store2(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_annotation_store2(name, request_options=request_options))

    async def list_annotation_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoresRequest | AnnotationStoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoresResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation stores.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_annotation_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def update_annotation_store2(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAnnotationStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates an annotation store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_annotation_store2(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAnnotationStoresWithRawResponse:
        return self._with_raw_response


class AnnotationStoresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_annotation_store2(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates an annotation store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreRequest | AnnotationStoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAnnotationStoreResponse],
            error_mapper=create_annotation_store2_error_mapper,
            request_options=request_options,
        )

    def delete_annotation_store2(
        self, name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes an annotation store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAnnotationStoreResponse],
            error_mapper=delete_annotation_store2_error_mapper,
            request_options=request_options,
        )

    def get_annotation_store2(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnnotationStoreResponse],
            error_mapper=get_annotation_store2_error_mapper,
            request_options=request_options,
        )

    def list_annotation_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoresRequest | AnnotationStoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoresResponse, ListAnnotationStoresErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation stores.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoresRequest | AnnotationStoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnnotationStoresResponse],
            error_mapper=list_annotation_stores_error_mapper,
            request_options=request_options,
        )

    def update_annotation_store2(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates an annotation store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAnnotationStoreResponse],
            error_mapper=update_annotation_store2_error_mapper,
            request_options=request_options,
        )


class AsyncAnnotationStoresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_annotation_store2(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates an annotation store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreRequest | AnnotationStoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAnnotationStoreResponse],
            error_mapper=create_annotation_store2_error_mapper,
            request_options=request_options,
        )

    async def delete_annotation_store2(
        self, name: str, *, force: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes an annotation store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAnnotationStoreResponse],
            error_mapper=delete_annotation_store2_error_mapper,
            request_options=request_options,
        )

    async def get_annotation_store2(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnnotationStoreResponse],
            error_mapper=get_annotation_store2_error_mapper,
            request_options=request_options,
        )

    async def list_annotation_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoresRequest | AnnotationStoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoresResponse, ListAnnotationStoresErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation stores.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoresRequest | AnnotationStoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnnotationStoresResponse],
            error_mapper=list_annotation_stores_error_mapper,
            request_options=request_options,
        )

    async def update_annotation_store2(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStore2ErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates an annotation store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAnnotationStoreResponse],
            error_mapper=update_annotation_store2_error_mapper,
            request_options=request_options,
        )
