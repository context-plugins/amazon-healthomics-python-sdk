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
from ..errors.accept_share_error import AcceptShareErrorBody, accept_share_error_mapper
from ..errors.create_share_error import CreateShareErrorBody, create_share_error_mapper
from ..errors.delete_share_error import DeleteShareErrorBody, delete_share_error_mapper
from ..errors.get_share_error import GetShareErrorBody, get_share_error_mapper
from ..errors.list_shares2_error import ListShares2ErrorBody, list_shares2_error_mapper
from ..models.accept_share_response import AcceptShareResponse
from ..models.create_share_response import CreateShareResponse
from ..models.delete_share_response import DeleteShareResponse
from ..models.get_share_response import GetShareResponse
from ..models.list_shares_response import ListSharesResponse
from ..models.share_request import ShareRequest, ShareRequestDict
from ..models.shares_request import SharesRequest, SharesRequestDict
from ..server.server import Server


class Share:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ShareWithRawResponse(client, server, auth)

    def accept_share(
        self, share_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AcceptShareResponse:
        """Accept a resource share request.

        Args:
            share_id: The ID of the resource share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.accept_share(share_id, request_options=request_options))

    def create_share(
        self,
        *,
        body: ShareRequest | ShareRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateShareResponse:
        """Creates a cross-account shared resource. The resource owner makes an offer to share the resource with the
        principal subscriber (an Amazon Web Services user with a different account than the resource owner). The
        following resources support cross-account sharing: HealthOmics variant stores HealthOmics annotation stores
        Private workflows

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
        return unwrap(self._with_raw_response.create_share(body=body, request_options=request_options))

    def delete_share(
        self, share_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteShareResponse:
        """Deletes a resource share. If you are the resource owner, the subscriber will no longer have access to the
        shared resource. If you are the subscriber, this operation deletes your access to the share.

        Args:
            share_id: The ID for the resource share to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_share(share_id, request_options=request_options))

    def get_share(self, share_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetShareResponse:
        """Retrieves the metadata for the specified resource share.

        Args:
            share_id: The ID of the share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_share(share_id, request_options=request_options))

    def list_shares2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSharesResponse:
        """Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific
        subset of the shares.

        Args:
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            max_results: The maximum number of shares to return in one page of results.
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
            self._with_raw_response.list_shares2(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ShareWithRawResponse:
        return self._with_raw_response


class AsyncShare:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncShareWithRawResponse(client, server, auth)

    async def accept_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AcceptShareResponse:
        """Accept a resource share request.

        Args:
            share_id: The ID of the resource share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.accept_share(share_id, request_options=request_options))

    async def create_share(
        self,
        *,
        body: ShareRequest | ShareRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateShareResponse:
        """Creates a cross-account shared resource. The resource owner makes an offer to share the resource with the
        principal subscriber (an Amazon Web Services user with a different account than the resource owner). The
        following resources support cross-account sharing: HealthOmics variant stores HealthOmics annotation stores
        Private workflows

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
        return unwrap(await self._with_raw_response.create_share(body=body, request_options=request_options))

    async def delete_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteShareResponse:
        """Deletes a resource share. If you are the resource owner, the subscriber will no longer have access to the
        shared resource. If you are the subscriber, this operation deletes your access to the share.

        Args:
            share_id: The ID for the resource share to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_share(share_id, request_options=request_options))

    async def get_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetShareResponse:
        """Retrieves the metadata for the specified resource share.

        Args:
            share_id: The ID of the share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_share(share_id, request_options=request_options))

    async def list_shares2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSharesResponse:
        """Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific
        subset of the shares.

        Args:
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            max_results: The maximum number of shares to return in one page of results.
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
            await self._with_raw_response.list_shares2(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncShareWithRawResponse:
        return self._with_raw_response


class ShareWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_share(
        self, share_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptShareResponse, AcceptShareErrorBody]:
        """Accept a resource share request.

        Args:
            share_id: The ID of the resource share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptShareResponse],
            error_mapper=accept_share_error_mapper,
            request_options=request_options,
        )

    def create_share(
        self,
        *,
        body: ShareRequest | ShareRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateShareResponse, CreateShareErrorBody]:
        """Creates a cross-account shared resource. The resource owner makes an offer to share the resource with the
        principal subscriber (an Amazon Web Services user with a different account than the resource owner). The
        following resources support cross-account sharing: HealthOmics variant stores HealthOmics annotation stores
        Private workflows

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/share"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ShareRequest | ShareRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateShareResponse],
            error_mapper=create_share_error_mapper,
            request_options=request_options,
        )

    def delete_share(
        self, share_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteShareResponse, DeleteShareErrorBody]:
        """Deletes a resource share. If you are the resource owner, the subscriber will no longer have access to the
        shared resource. If you are the subscriber, this operation deletes your access to the share.

        Args:
            share_id: The ID for the resource share to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteShareResponse],
            error_mapper=delete_share_error_mapper,
            request_options=request_options,
        )

    def get_share(
        self, share_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetShareResponse, GetShareErrorBody]:
        """Retrieves the metadata for the specified resource share.

        Args:
            share_id: The ID of the share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetShareResponse],
            error_mapper=get_share_error_mapper,
            request_options=request_options,
        )

    def list_shares2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSharesResponse, ListShares2ErrorBody]:
        """Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific
        subset of the shares.

        Args:
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            max_results: The maximum number of shares to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/shares"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SharesRequest | SharesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSharesResponse],
            error_mapper=list_shares2_error_mapper,
            request_options=request_options,
        )


class AsyncShareWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptShareResponse, AcceptShareErrorBody]:
        """Accept a resource share request.

        Args:
            share_id: The ID of the resource share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptShareResponse],
            error_mapper=accept_share_error_mapper,
            request_options=request_options,
        )

    async def create_share(
        self,
        *,
        body: ShareRequest | ShareRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateShareResponse, CreateShareErrorBody]:
        """Creates a cross-account shared resource. The resource owner makes an offer to share the resource with the
        principal subscriber (an Amazon Web Services user with a different account than the resource owner). The
        following resources support cross-account sharing: HealthOmics variant stores HealthOmics annotation stores
        Private workflows

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/share"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ShareRequest | ShareRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateShareResponse],
            error_mapper=create_share_error_mapper,
            request_options=request_options,
        )

    async def delete_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteShareResponse, DeleteShareErrorBody]:
        """Deletes a resource share. If you are the resource owner, the subscriber will no longer have access to the
        shared resource. If you are the subscriber, this operation deletes your access to the share.

        Args:
            share_id: The ID for the resource share to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteShareResponse],
            error_mapper=delete_share_error_mapper,
            request_options=request_options,
        )

    async def get_share(
        self, share_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetShareResponse, GetShareErrorBody]:
        """Retrieves the metadata for the specified resource share.

        Args:
            share_id: The ID of the share.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/share/{shareId}"),
            path_params=[param[str]("shareId", share_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetShareResponse],
            error_mapper=get_share_error_mapper,
            request_options=request_options,
        )

    async def list_shares2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSharesResponse, ListShares2ErrorBody]:
        """Retrieves the resource shares associated with an account. Use the filter parameter to retrieve a specific
        subset of the shares.

        Args:
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            max_results: The maximum number of shares to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/shares"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SharesRequest | SharesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSharesResponse],
            error_mapper=list_shares2_error_mapper,
            request_options=request_options,
        )
