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
from ..errors.create_configuration_error import CreateConfigurationErrorBody, create_configuration_error_mapper
from ..errors.delete_configuration_error import DeleteConfigurationErrorBody, delete_configuration_error_mapper
from ..errors.get_configuration_error import GetConfigurationErrorBody, get_configuration_error_mapper
from ..errors.list_configurations_error import ListConfigurationsErrorBody, list_configurations_error_mapper
from ..models.configuration_request import ConfigurationRequest, ConfigurationRequestDict
from ..models.create_configuration_response import CreateConfigurationResponse
from ..models.get_configuration_response import GetConfigurationResponse
from ..models.list_configurations_response import ListConfigurationsResponse
from ..server.server import Server


class Configuration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigurationWithRawResponse(client, server, auth)

    def create_configuration(
        self,
        *,
        body: ConfigurationRequest | ConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConfigurationResponse:
        """Create a new configuration.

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
        return unwrap(self._with_raw_response.create_configuration(body=body, request_options=request_options))

    def delete_configuration(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Delete an existing configuration.

        Args:
            name: Configuration name to delete.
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
        return unwrap(self._with_raw_response.delete_configuration(name, request_options=request_options))

    def get_configuration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConfigurationResponse:
        """Retrieve configuration details for specified name.

        Args:
            name: Configuration name to retrieve.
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
        return unwrap(self._with_raw_response.get_configuration(name, request_options=request_options))

    def list_configurations(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfigurationsResponse:
        """List all configurations for the account.

        Args:
            max_results: Maximum number of results to return.
            starting_token: Pagination token for retrieving next page of results.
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
            self._with_raw_response.list_configurations(
                max_results=max_results, starting_token=starting_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigurationWithRawResponse(client, server, auth)

    async def create_configuration(
        self,
        *,
        body: ConfigurationRequest | ConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConfigurationResponse:
        """Create a new configuration.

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
        return unwrap(await self._with_raw_response.create_configuration(body=body, request_options=request_options))

    async def delete_configuration(self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Delete an existing configuration.

        Args:
            name: Configuration name to delete.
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
        return unwrap(await self._with_raw_response.delete_configuration(name, request_options=request_options))

    async def get_configuration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConfigurationResponse:
        """Retrieve configuration details for specified name.

        Args:
            name: Configuration name to retrieve.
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
        return unwrap(await self._with_raw_response.get_configuration(name, request_options=request_options))

    async def list_configurations(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfigurationsResponse:
        """List all configurations for the account.

        Args:
            max_results: Maximum number of results to return.
            starting_token: Pagination token for retrieving next page of results.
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
            await self._with_raw_response.list_configurations(
                max_results=max_results, starting_token=starting_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigurationWithRawResponse:
        return self._with_raw_response


class ConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_configuration(
        self,
        *,
        body: ConfigurationRequest | ConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfigurationResponse, CreateConfigurationErrorBody]:
        """Create a new configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationRequest | ConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConfigurationResponse],
            error_mapper=create_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_configuration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConfigurationErrorBody]:
        """Delete an existing configuration.

        Args:
            name: Configuration name to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/configuration/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_configuration_error_mapper,
            request_options=request_options,
        )

    def get_configuration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]:
        """Retrieve configuration details for specified name.

        Args:
            name: Configuration name to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuration/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfigurationResponse],
            error_mapper=get_configuration_error_mapper,
            request_options=request_options,
        )

    def list_configurations(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationsResponse, ListConfigurationsErrorBody]:
        """List all configurations for the account.

        Args:
            max_results: Maximum number of results to return.
            starting_token: Pagination token for retrieving next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuration"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("startingToken", starting_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfigurationsResponse],
            error_mapper=list_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_configuration(
        self,
        *,
        body: ConfigurationRequest | ConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConfigurationResponse, CreateConfigurationErrorBody]:
        """Create a new configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationRequest | ConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConfigurationResponse],
            error_mapper=create_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_configuration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConfigurationErrorBody]:
        """Delete an existing configuration.

        Args:
            name: Configuration name to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/configuration/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_configuration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]:
        """Retrieve configuration details for specified name.

        Args:
            name: Configuration name to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuration/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfigurationResponse],
            error_mapper=get_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_configurations(
        self,
        *,
        max_results: int | None = None,
        starting_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationsResponse, ListConfigurationsErrorBody]:
        """List all configurations for the account.

        Args:
            max_results: Maximum number of results to return.
            starting_token: Pagination token for retrieving next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/configuration"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("startingToken", starting_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfigurationsResponse],
            error_mapper=list_configurations_error_mapper,
            request_options=request_options,
        )
