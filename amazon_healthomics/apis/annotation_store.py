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
from ..errors.create_annotation_store_error import CreateAnnotationStoreErrorBody, create_annotation_store_error_mapper
from ..errors.delete_annotation_store_error import DeleteAnnotationStoreErrorBody, delete_annotation_store_error_mapper
from ..errors.get_annotation_store_error import GetAnnotationStoreErrorBody, get_annotation_store_error_mapper
from ..errors.update_annotation_store_error import UpdateAnnotationStoreErrorBody, update_annotation_store_error_mapper
from ..models.annotation_store_request import AnnotationStoreRequest, AnnotationStoreRequestDict
from ..models.annotation_store_request_update_annotation_store import (
    AnnotationStoreRequestUpdateAnnotationStore,
    AnnotationStoreRequestUpdateAnnotationStoreDict,
)
from ..models.create_annotation_store_response import CreateAnnotationStoreResponse
from ..models.delete_annotation_store_response import DeleteAnnotationStoreResponse
from ..models.get_annotation_store_response import GetAnnotationStoreResponse
from ..models.update_annotation_store_response import UpdateAnnotationStoreResponse
from ..server.server import Server


class AnnotationStore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnnotationStoreWithRawResponse(client, server, auth)

    def create_annotation_store(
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
        return unwrap(self._with_raw_response.create_annotation_store(body=body, request_options=request_options))

    def delete_annotation_store(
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
            self._with_raw_response.delete_annotation_store(name, force=force, request_options=request_options)
        )

    def get_annotation_store(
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
        return unwrap(self._with_raw_response.get_annotation_store(name, request_options=request_options))

    def update_annotation_store(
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
        return unwrap(self._with_raw_response.update_annotation_store(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AnnotationStoreWithRawResponse:
        return self._with_raw_response


class AsyncAnnotationStore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnnotationStoreWithRawResponse(client, server, auth)

    async def create_annotation_store(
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
        return unwrap(await self._with_raw_response.create_annotation_store(body=body, request_options=request_options))

    async def delete_annotation_store(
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
            await self._with_raw_response.delete_annotation_store(name, force=force, request_options=request_options)
        )

    async def get_annotation_store(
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
        return unwrap(await self._with_raw_response.get_annotation_store(name, request_options=request_options))

    async def update_annotation_store(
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
            await self._with_raw_response.update_annotation_store(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAnnotationStoreWithRawResponse:
        return self._with_raw_response


class AnnotationStoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_annotation_store(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStoreErrorBody]:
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
            error_mapper=create_annotation_store_error_mapper,
            request_options=request_options,
        )

    def delete_annotation_store(
        self, name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStoreErrorBody]:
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
            error_mapper=delete_annotation_store_error_mapper,
            request_options=request_options,
        )

    def get_annotation_store(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStoreErrorBody]:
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
            error_mapper=get_annotation_store_error_mapper,
            request_options=request_options,
        )

    def update_annotation_store(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStoreErrorBody]:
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
            error_mapper=update_annotation_store_error_mapper,
            request_options=request_options,
        )


class AsyncAnnotationStoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_annotation_store(
        self,
        *,
        body: AnnotationStoreRequest | AnnotationStoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreResponse, CreateAnnotationStoreErrorBody]:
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
            error_mapper=create_annotation_store_error_mapper,
            request_options=request_options,
        )

    async def delete_annotation_store(
        self, name: str, *, force: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAnnotationStoreResponse, DeleteAnnotationStoreErrorBody]:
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
            error_mapper=delete_annotation_store_error_mapper,
            request_options=request_options,
        )

    async def get_annotation_store(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreResponse, GetAnnotationStoreErrorBody]:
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
            error_mapper=get_annotation_store_error_mapper,
            request_options=request_options,
        )

    async def update_annotation_store(
        self,
        name: str,
        *,
        body: (
            AnnotationStoreRequestUpdateAnnotationStore | AnnotationStoreRequestUpdateAnnotationStoreDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreResponse, UpdateAnnotationStoreErrorBody]:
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
            error_mapper=update_annotation_store_error_mapper,
            request_options=request_options,
        )
