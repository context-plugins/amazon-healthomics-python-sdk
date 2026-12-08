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
from ..errors.create_variant_store_error import CreateVariantStoreErrorBody, create_variant_store_error_mapper
from ..errors.delete_variant_store_error import DeleteVariantStoreErrorBody, delete_variant_store_error_mapper
from ..errors.get_variant_store_error import GetVariantStoreErrorBody, get_variant_store_error_mapper
from ..errors.update_variant_store_error import UpdateVariantStoreErrorBody, update_variant_store_error_mapper
from ..models.create_variant_store_response import CreateVariantStoreResponse
from ..models.delete_variant_store_response import DeleteVariantStoreResponse
from ..models.get_variant_store_response import GetVariantStoreResponse
from ..models.update_variant_store_response import UpdateVariantStoreResponse
from ..models.variant_store_request import VariantStoreRequest, VariantStoreRequestDict
from ..models.variant_store_request_update_variant_store import (
    VariantStoreRequestUpdateVariantStore,
    VariantStoreRequestUpdateVariantStoreDict,
)
from ..server.server import Server


class VariantStore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VariantStoreWithRawResponse(client, server, auth)

    def create_variant_store(
        self,
        *,
        body: VariantStoreRequest | VariantStoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates a variant store.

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
        return unwrap(self._with_raw_response.create_variant_store(body=body, request_options=request_options))

    def delete_variant_store(
        self, name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes a variant store.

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
        return unwrap(self._with_raw_response.delete_variant_store(name, force=force, request_options=request_options))

    def get_variant_store(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant store.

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
        return unwrap(self._with_raw_response.get_variant_store(name, request_options=request_options))

    def update_variant_store(
        self,
        name: str,
        *,
        body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates a variant store.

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
        return unwrap(self._with_raw_response.update_variant_store(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> VariantStoreWithRawResponse:
        return self._with_raw_response


class AsyncVariantStore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVariantStoreWithRawResponse(client, server, auth)

    async def create_variant_store(
        self,
        *,
        body: VariantStoreRequest | VariantStoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates a variant store.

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
        return unwrap(await self._with_raw_response.create_variant_store(body=body, request_options=request_options))

    async def delete_variant_store(
        self, name: str, *, force: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes a variant store.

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
            await self._with_raw_response.delete_variant_store(name, force=force, request_options=request_options)
        )

    async def get_variant_store(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant store.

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
        return unwrap(await self._with_raw_response.get_variant_store(name, request_options=request_options))

    async def update_variant_store(
        self,
        name: str,
        *,
        body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateVariantStoreResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates a variant store.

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
            await self._with_raw_response.update_variant_store(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVariantStoreWithRawResponse:
        return self._with_raw_response


class VariantStoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_variant_store(
        self,
        *,
        body: VariantStoreRequest | VariantStoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVariantStoreResponse, CreateVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates a variant store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/variantStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VariantStoreRequest | VariantStoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVariantStoreResponse],
            error_mapper=create_variant_store_error_mapper,
            request_options=request_options,
        )

    def delete_variant_store(
        self, name: str, *, force: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVariantStoreResponse, DeleteVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes a variant store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteVariantStoreResponse],
            error_mapper=delete_variant_store_error_mapper,
            request_options=request_options,
        )

    def get_variant_store(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVariantStoreResponse, GetVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVariantStoreResponse],
            error_mapper=get_variant_store_error_mapper,
            request_options=request_options,
        )

    def update_variant_store(
        self,
        name: str,
        *,
        body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVariantStoreResponse, UpdateVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates a variant store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVariantStoreResponse],
            error_mapper=update_variant_store_error_mapper,
            request_options=request_options,
        )


class AsyncVariantStoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_variant_store(
        self,
        *,
        body: VariantStoreRequest | VariantStoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVariantStoreResponse, CreateVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Creates a variant store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/variantStore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VariantStoreRequest | VariantStoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVariantStoreResponse],
            error_mapper=create_variant_store_error_mapper,
            request_options=request_options,
        )

    async def delete_variant_store(
        self, name: str, *, force: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVariantStoreResponse, DeleteVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Deletes a variant store.

        Args:
            name: The store's name.
            force: Whether to force deletion.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteVariantStoreResponse],
            error_mapper=delete_variant_store_error_mapper,
            request_options=request_options,
        )

    async def get_variant_store(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVariantStoreResponse, GetVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant store.

        Args:
            name: The store's name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVariantStoreResponse],
            error_mapper=get_variant_store_error_mapper,
            request_options=request_options,
        )

    async def update_variant_store(
        self,
        name: str,
        *,
        body: VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVariantStoreResponse, UpdateVariantStoreErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Updates a variant store.

        Args:
            name: A name for the store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/variantStore/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VariantStoreRequestUpdateVariantStore | VariantStoreRequestUpdateVariantStoreDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVariantStoreResponse],
            error_mapper=update_variant_store_error_mapper,
            request_options=request_options,
        )
