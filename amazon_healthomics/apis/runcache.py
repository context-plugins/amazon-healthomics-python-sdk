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
from ..errors.create_run_cache_error import CreateRunCacheErrorBody, create_run_cache_error_mapper
from ..errors.delete_run_cache_error import DeleteRunCacheErrorBody, delete_run_cache_error_mapper
from ..errors.get_run_cache_error import GetRunCacheErrorBody, get_run_cache_error_mapper
from ..errors.list_run_caches_error import ListRunCachesErrorBody, list_run_caches_error_mapper
from ..errors.update_run_cache_error import UpdateRunCacheErrorBody, update_run_cache_error_mapper
from ..models.create_run_cache_response import CreateRunCacheResponse
from ..models.get_run_cache_response import GetRunCacheResponse
from ..models.list_run_caches_response import ListRunCachesResponse
from ..models.run_cache_request import RunCacheRequest, RunCacheRequestDict
from ..models.run_cache_request_update_run_cache import RunCacheRequestUpdateRunCache, RunCacheRequestUpdateRunCacheDict
from ..server.server import Server


class Runcache:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RuncacheWithRawResponse(client, server, auth)

    def create_run_cache(
        self,
        *,
        body: RunCacheRequest | RunCacheRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRunCacheResponse:
        """Creates a run cache to store and reference task outputs from completed private runs. Specify an Amazon S3
        location where Amazon Web Services HealthOmics saves the cached data. This data must be immediately accessible
        and not in an archived state. You can save intermediate task files to a run cache if they are declared as task
        outputs in the workflow definition file. For more information, see Call caching and Creating a run cache in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_run_cache(body=body, request_options=request_options))

    def delete_run_cache(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a run cache and returns a response with no body if the operation is successful. This action removes
        the cache metadata stored in the service account, but does not delete the data in Amazon S3. You can access the
        cache data in Amazon S3, for inspection or to troubleshoot issues. You can remove old cache data using standard
        S3 Delete operations. For more information, see Deleting a run cache in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            id_: Run cache identifier for the cache you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_run_cache(id_, request_options=request_options))

    def get_run_cache(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetRunCacheResponse:
        """Retrieves detailed information about the specified run cache using its ID. For more information, see Call
        caching for Amazon Web Services HealthOmics runs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_run_cache(id_, request_options=request_options))

    def list_run_caches(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRunCachesResponse:
        """Retrieves a list of your run caches and the metadata for each cache.

        Args:
            max_results: The maximum number of results to return.
            starting_token: Optional pagination token returned from a prior call to the ListRunCaches API operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_run_caches(
                max_results=max_results, starting_token=starting_token, request_options=request_options
            ),
        )

    def update_run_cache(
        self,
        id_: str,
        *,
        body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a run cache using its ID and returns a response with no body if the operation is successful. You can
        update the run cache description, name, or the default run cache behavior with CACHE_ON_FAILURE or CACHE_ALWAYS.
        To confirm that your run cache settings have been properly updated, use the GetRunCache API operation. For more
        information, see How call caching works in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_run_cache(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RuncacheWithRawResponse:
        return self._with_raw_response


class AsyncRuncache:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRuncacheWithRawResponse(client, server, auth)

    async def create_run_cache(
        self,
        *,
        body: RunCacheRequest | RunCacheRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRunCacheResponse:
        """Creates a run cache to store and reference task outputs from completed private runs. Specify an Amazon S3
        location where Amazon Web Services HealthOmics saves the cached data. This data must be immediately accessible
        and not in an archived state. You can save intermediate task files to a run cache if they are declared as task
        outputs in the workflow definition file. For more information, see Call caching and Creating a run cache in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_run_cache(body=body, request_options=request_options))

    async def delete_run_cache(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a run cache and returns a response with no body if the operation is successful. This action removes
        the cache metadata stored in the service account, but does not delete the data in Amazon S3. You can access the
        cache data in Amazon S3, for inspection or to troubleshoot issues. You can remove old cache data using standard
        S3 Delete operations. For more information, see Deleting a run cache in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            id_: Run cache identifier for the cache you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_run_cache(id_, request_options=request_options))

    async def get_run_cache(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRunCacheResponse:
        """Retrieves detailed information about the specified run cache using its ID. For more information, see Call
        caching for Amazon Web Services HealthOmics runs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_run_cache(id_, request_options=request_options))

    async def list_run_caches(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRunCachesResponse:
        """Retrieves a list of your run caches and the metadata for each cache.

        Args:
            max_results: The maximum number of results to return.
            starting_token: Optional pagination token returned from a prior call to the ListRunCaches API operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_run_caches(
                max_results=max_results, starting_token=starting_token, request_options=request_options
            ),
        )

    async def update_run_cache(
        self,
        id_: str,
        *,
        body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a run cache using its ID and returns a response with no body if the operation is successful. You can
        update the run cache description, name, or the default run cache behavior with CACHE_ON_FAILURE or CACHE_ALWAYS.
        To confirm that your run cache settings have been properly updated, use the GetRunCache API operation. For more
        information, see How call caching works in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_run_cache(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRuncacheWithRawResponse:
        return self._with_raw_response


class RuncacheWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_run_cache(
        self,
        *,
        body: RunCacheRequest | RunCacheRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRunCacheResponse, CreateRunCacheErrorBody]:
        """Creates a run cache to store and reference task outputs from completed private runs. Specify an Amazon S3
        location where Amazon Web Services HealthOmics saves the cached data. This data must be immediately accessible
        and not in an archived state. You can save intermediate task files to a run cache if they are declared as task
        outputs in the workflow definition file. For more information, see Call caching and Creating a run cache in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunCacheRequest | RunCacheRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRunCacheResponse],
            error_mapper=create_run_cache_error_mapper,
            request_options=request_options,
        )

    def delete_run_cache(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunCacheErrorBody]:
        """Deletes a run cache and returns a response with no body if the operation is successful. This action removes
        the cache metadata stored in the service account, but does not delete the data in Amazon S3. You can access the
        cache data in Amazon S3, for inspection or to troubleshoot issues. You can remove old cache data using standard
        S3 Delete operations. For more information, see Deleting a run cache in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            id_: Run cache identifier for the cache you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_run_cache_error_mapper,
            request_options=request_options,
        )

    def get_run_cache(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunCacheResponse, GetRunCacheErrorBody]:
        """Retrieves detailed information about the specified run cache using its ID. For more information, see Call
        caching for Amazon Web Services HealthOmics runs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRunCacheResponse],
            error_mapper=get_run_cache_error_mapper,
            request_options=request_options,
        )

    def list_run_caches(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunCachesResponse, ListRunCachesErrorBody]:
        """Retrieves a list of your run caches and the metadata for each cache.

        Args:
            max_results: The maximum number of results to return.
            starting_token: Optional pagination token returned from a prior call to the ListRunCaches API operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runCache"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("startingToken", starting_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRunCachesResponse],
            error_mapper=list_run_caches_error_mapper,
            request_options=request_options,
        )

    def update_run_cache(
        self,
        id_: str,
        *,
        body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRunCacheErrorBody]:
        """Updates a run cache using its ID and returns a response with no body if the operation is successful. You can
        update the run cache description, name, or the default run cache behavior with CACHE_ON_FAILURE or CACHE_ALWAYS.
        To confirm that your run cache settings have been properly updated, use the GetRunCache API operation. For more
        information, see How call caching works in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_run_cache_error_mapper,
            request_options=request_options,
        )


class AsyncRuncacheWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_run_cache(
        self,
        *,
        body: RunCacheRequest | RunCacheRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRunCacheResponse, CreateRunCacheErrorBody]:
        """Creates a run cache to store and reference task outputs from completed private runs. Specify an Amazon S3
        location where Amazon Web Services HealthOmics saves the cached data. This data must be immediately accessible
        and not in an archived state. You can save intermediate task files to a run cache if they are declared as task
        outputs in the workflow definition file. For more information, see Call caching and Creating a run cache in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runCache"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunCacheRequest | RunCacheRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRunCacheResponse],
            error_mapper=create_run_cache_error_mapper,
            request_options=request_options,
        )

    async def delete_run_cache(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunCacheErrorBody]:
        """Deletes a run cache and returns a response with no body if the operation is successful. This action removes
        the cache metadata stored in the service account, but does not delete the data in Amazon S3. You can access the
        cache data in Amazon S3, for inspection or to troubleshoot issues. You can remove old cache data using standard
        S3 Delete operations. For more information, see Deleting a run cache in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            id_: Run cache identifier for the cache you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_run_cache_error_mapper,
            request_options=request_options,
        )

    async def get_run_cache(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunCacheResponse, GetRunCacheErrorBody]:
        """Retrieves detailed information about the specified run cache using its ID. For more information, see Call
        caching for Amazon Web Services HealthOmics runs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRunCacheResponse],
            error_mapper=get_run_cache_error_mapper,
            request_options=request_options,
        )

    async def list_run_caches(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunCachesResponse, ListRunCachesErrorBody]:
        """Retrieves a list of your run caches and the metadata for each cache.

        Args:
            max_results: The maximum number of results to return.
            starting_token: Optional pagination token returned from a prior call to the ListRunCaches API operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runCache"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("startingToken", starting_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRunCachesResponse],
            error_mapper=list_run_caches_error_mapper,
            request_options=request_options,
        )

    async def update_run_cache(
        self,
        id_: str,
        *,
        body: RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRunCacheErrorBody]:
        """Updates a run cache using its ID and returns a response with no body if the operation is successful. You can
        update the run cache description, name, or the default run cache behavior with CACHE_ON_FAILURE or CACHE_ALWAYS.
        To confirm that your run cache settings have been properly updated, use the GetRunCache API operation. For more
        information, see How call caching works in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The identifier of the run cache you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runCache/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunCacheRequestUpdateRunCache | RunCacheRequestUpdateRunCacheDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_run_cache_error_mapper,
            request_options=request_options,
        )
