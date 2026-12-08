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
from ..errors.delete_annotation_store_versions_error import (
    DeleteAnnotationStoreVersionsErrorBody,
    delete_annotation_store_versions_error_mapper,
)
from ..errors.list_annotation_store_versions_error import (
    ListAnnotationStoreVersionsErrorBody,
    list_annotation_store_versions_error_mapper,
)
from ..errors.list_shares_error import ListSharesErrorBody, list_shares_error_mapper
from ..models.annotation_store_versions_delete_request import (
    AnnotationStoreVersionsDeleteRequest,
    AnnotationStoreVersionsDeleteRequestDict,
)
from ..models.annotation_store_versions_request import (
    AnnotationStoreVersionsRequest,
    AnnotationStoreVersionsRequestDict,
)
from ..models.delete_annotation_store_versions_response import DeleteAnnotationStoreVersionsResponse
from ..models.list_annotation_store_versions_response import ListAnnotationStoreVersionsResponse
from ..models.list_shares_response import ListSharesResponse
from ..models.shares_request import SharesRequest, SharesRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def delete_annotation_store_versions(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAnnotationStoreVersionsResponse:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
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
            self._with_raw_response.delete_annotation_store_versions(
                name, force=force, body=body, request_options=request_options
            ),
        )

    def list_annotation_store_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoreVersionsResponse:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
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
            self._with_raw_response.list_annotation_store_versions(
                name, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def list_shares(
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
            self._with_raw_response.list_shares(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def delete_annotation_store_versions(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAnnotationStoreVersionsResponse:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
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
            await self._with_raw_response.delete_annotation_store_versions(
                name, force=force, body=body, request_options=request_options
            ),
        )

    async def list_annotation_store_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoreVersionsResponse:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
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
            await self._with_raw_response.list_annotation_store_versions(
                name, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def list_shares(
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
            await self._with_raw_response.list_shares(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_annotation_store_versions(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersionsErrorBody]:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions/delete"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAnnotationStoreVersionsResponse],
            error_mapper=delete_annotation_store_versions_error_mapper,
            request_options=request_options,
        )

    def list_annotation_store_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersionsErrorBody]:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions"),
            path_params=[param[str]("name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnnotationStoreVersionsResponse],
            error_mapper=list_annotation_store_versions_error_mapper,
            request_options=request_options,
        )

    def list_shares(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSharesResponse, ListSharesErrorBody]:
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
            error_mapper=list_shares_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_annotation_store_versions(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersionsErrorBody]:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions/delete"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAnnotationStoreVersionsResponse],
            error_mapper=delete_annotation_store_versions_error_mapper,
            request_options=request_options,
        )

    async def list_annotation_store_versions(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersionsErrorBody]:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions"),
            path_params=[param[str]("name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnnotationStoreVersionsResponse],
            error_mapper=list_annotation_store_versions_error_mapper,
            request_options=request_options,
        )

    async def list_shares(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: SharesRequest | SharesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSharesResponse, ListSharesErrorBody]:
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
            error_mapper=list_shares_error_mapper,
            request_options=request_options,
        )
