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
from ..errors.list_reference_stores2_error import ListReferenceStores2ErrorBody, list_reference_stores2_error_mapper
from ..models.list_reference_stores_response import ListReferenceStoresResponse
from ..models.referencestores_request import ReferencestoresRequest, ReferencestoresRequestDict
from ..server.server import Server


class Referencestores:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReferencestoresWithRawResponse(client, server, auth)

    def list_reference_stores2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReferenceStoresResponse:
        """Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For
        more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | RequestTimeoutException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_reference_stores2(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReferencestoresWithRawResponse:
        return self._with_raw_response


class AsyncReferencestores:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReferencestoresWithRawResponse(client, server, auth)

    async def list_reference_stores2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReferenceStoresResponse:
        """Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For
        more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            max_results: The maximum number of stores to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | RequestTimeoutException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_reference_stores2(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReferencestoresWithRawResponse:
        return self._with_raw_response


class ReferencestoresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_reference_stores2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceStoresResponse, ListReferenceStores2ErrorBody]:
        """Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For
        more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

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
            url_template=self._server.default("/referencestores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoresRequest | ReferencestoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReferenceStoresResponse],
            error_mapper=list_reference_stores2_error_mapper,
            request_options=request_options,
        )


class AsyncReferencestoresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_reference_stores2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceStoresResponse, ListReferenceStores2ErrorBody]:
        """Retrieves a list of reference stores linked to your account and returns their metadata in JSON format. For
        more information, see Creating a reference store in the Amazon Web Services HealthOmics User Guide.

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
            url_template=self._server.default("/referencestores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoresRequest | ReferencestoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReferenceStoresResponse],
            error_mapper=list_reference_stores2_error_mapper,
            request_options=request_options,
        )
