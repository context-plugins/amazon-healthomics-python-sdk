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
from ..errors.create_run_group_error import CreateRunGroupErrorBody, create_run_group_error_mapper
from ..errors.delete_run_group_error import DeleteRunGroupErrorBody, delete_run_group_error_mapper
from ..errors.get_run_group_error import GetRunGroupErrorBody, get_run_group_error_mapper
from ..errors.list_run_groups_error import ListRunGroupsErrorBody, list_run_groups_error_mapper
from ..errors.update_run_group_error import UpdateRunGroupErrorBody, update_run_group_error_mapper
from ..models.create_run_group_response import CreateRunGroupResponse
from ..models.get_run_group_response import GetRunGroupResponse
from ..models.list_run_groups_response import ListRunGroupsResponse
from ..models.run_group_request import RunGroupRequest, RunGroupRequestDict
from ..models.run_group_request_update_run_group import RunGroupRequestUpdateRunGroup, RunGroupRequestUpdateRunGroupDict
from ..server.server import Server


class RunGroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RunGroupWithRawResponse(client, server, auth)

    def create_run_group(
        self,
        *,
        body: RunGroupRequest | RunGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRunGroupResponse:
        """Creates a run group to limit the compute resources for the runs that are added to the group. Returns an ARN,
        ID, and tags for the run group.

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
        return unwrap(self._with_raw_response.create_run_group(body=body, request_options=request_options))

    def delete_run_group(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a run group and returns a response with no body if the operation is successful. To verify that the
        run group is deleted: Use ListRunGroups to confirm the workflow no longer appears in the list. Use GetRunGroup
        to verify the workflow cannot be found.

        Args:
            id_: The run group's ID.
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
        return unwrap(self._with_raw_response.delete_run_group(id_, request_options=request_options))

    def get_run_group(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetRunGroupResponse:
        """Gets information about a run group and returns its metadata.

        Args:
            id_: The group's ID.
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
        return unwrap(self._with_raw_response.get_run_group(id_, request_options=request_options))

    def list_run_groups(
        self,
        *,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRunGroupsResponse:
        """Retrieves a list of all run groups and returns the metadata for each run group.

        Args:
            name: The run groups' name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run groups to return in one page of results.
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
            self._with_raw_response.list_run_groups(
                name=name, starting_token=starting_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_run_group(
        self,
        id_: str,
        *,
        body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the settings of a run group and returns a response with no body if the operation is successful. You
        can update the following settings with UpdateRunGroup: Maximum number of CPUs Run time (measured in minutes)
        Number of GPUs Number of concurrent runs Group name To confirm that the settings have been successfully updated,
        use the ListRunGroups or GetRunGroup API operations to verify that the desired changes have been made.

        Args:
            id_: The group's ID.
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
        return unwrap(self._with_raw_response.update_run_group(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RunGroupWithRawResponse:
        return self._with_raw_response


class AsyncRunGroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRunGroupWithRawResponse(client, server, auth)

    async def create_run_group(
        self,
        *,
        body: RunGroupRequest | RunGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRunGroupResponse:
        """Creates a run group to limit the compute resources for the runs that are added to the group. Returns an ARN,
        ID, and tags for the run group.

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
        return unwrap(await self._with_raw_response.create_run_group(body=body, request_options=request_options))

    async def delete_run_group(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a run group and returns a response with no body if the operation is successful. To verify that the
        run group is deleted: Use ListRunGroups to confirm the workflow no longer appears in the list. Use GetRunGroup
        to verify the workflow cannot be found.

        Args:
            id_: The run group's ID.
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
        return unwrap(await self._with_raw_response.delete_run_group(id_, request_options=request_options))

    async def get_run_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRunGroupResponse:
        """Gets information about a run group and returns its metadata.

        Args:
            id_: The group's ID.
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
        return unwrap(await self._with_raw_response.get_run_group(id_, request_options=request_options))

    async def list_run_groups(
        self,
        *,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRunGroupsResponse:
        """Retrieves a list of all run groups and returns the metadata for each run group.

        Args:
            name: The run groups' name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run groups to return in one page of results.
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
            await self._with_raw_response.list_run_groups(
                name=name, starting_token=starting_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_run_group(
        self,
        id_: str,
        *,
        body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the settings of a run group and returns a response with no body if the operation is successful. You
        can update the following settings with UpdateRunGroup: Maximum number of CPUs Run time (measured in minutes)
        Number of GPUs Number of concurrent runs Group name To confirm that the settings have been successfully updated,
        use the ListRunGroups or GetRunGroup API operations to verify that the desired changes have been made.

        Args:
            id_: The group's ID.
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
        return unwrap(await self._with_raw_response.update_run_group(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRunGroupWithRawResponse:
        return self._with_raw_response


class RunGroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_run_group(
        self,
        *,
        body: RunGroupRequest | RunGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRunGroupResponse, CreateRunGroupErrorBody]:
        """Creates a run group to limit the compute resources for the runs that are added to the group. Returns an ARN,
        ID, and tags for the run group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunGroupRequest | RunGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRunGroupResponse],
            error_mapper=create_run_group_error_mapper,
            request_options=request_options,
        )

    def delete_run_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunGroupErrorBody]:
        """Deletes a run group and returns a response with no body if the operation is successful. To verify that the
        run group is deleted: Use ListRunGroups to confirm the workflow no longer appears in the list. Use GetRunGroup
        to verify the workflow cannot be found.

        Args:
            id_: The run group's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_run_group_error_mapper,
            request_options=request_options,
        )

    def get_run_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunGroupResponse, GetRunGroupErrorBody]:
        """Gets information about a run group and returns its metadata.

        Args:
            id_: The group's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRunGroupResponse],
            error_mapper=get_run_group_error_mapper,
            request_options=request_options,
        )

    def list_run_groups(
        self,
        *,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunGroupsResponse, ListRunGroupsErrorBody]:
        """Retrieves a list of all run groups and returns the metadata for each run group.

        Args:
            name: The run groups' name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run groups to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runGroup"),
            query_params=[
                param[str | None]("name", name),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRunGroupsResponse],
            error_mapper=list_run_groups_error_mapper,
            request_options=request_options,
        )

    def update_run_group(
        self,
        id_: str,
        *,
        body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRunGroupErrorBody]:
        """Updates the settings of a run group and returns a response with no body if the operation is successful. You
        can update the following settings with UpdateRunGroup: Maximum number of CPUs Run time (measured in minutes)
        Number of GPUs Number of concurrent runs Group name To confirm that the settings have been successfully updated,
        use the ListRunGroups or GetRunGroup API operations to verify that the desired changes have been made.

        Args:
            id_: The group's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_run_group_error_mapper,
            request_options=request_options,
        )


class AsyncRunGroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_run_group(
        self,
        *,
        body: RunGroupRequest | RunGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRunGroupResponse, CreateRunGroupErrorBody]:
        """Creates a run group to limit the compute resources for the runs that are added to the group. Returns an ARN,
        ID, and tags for the run group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunGroupRequest | RunGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRunGroupResponse],
            error_mapper=create_run_group_error_mapper,
            request_options=request_options,
        )

    async def delete_run_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunGroupErrorBody]:
        """Deletes a run group and returns a response with no body if the operation is successful. To verify that the
        run group is deleted: Use ListRunGroups to confirm the workflow no longer appears in the list. Use GetRunGroup
        to verify the workflow cannot be found.

        Args:
            id_: The run group's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_run_group_error_mapper,
            request_options=request_options,
        )

    async def get_run_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunGroupResponse, GetRunGroupErrorBody]:
        """Gets information about a run group and returns its metadata.

        Args:
            id_: The group's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRunGroupResponse],
            error_mapper=get_run_group_error_mapper,
            request_options=request_options,
        )

    async def list_run_groups(
        self,
        *,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunGroupsResponse, ListRunGroupsErrorBody]:
        """Retrieves a list of all run groups and returns the metadata for each run group.

        Args:
            name: The run groups' name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run groups to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runGroup"),
            query_params=[
                param[str | None]("name", name),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRunGroupsResponse],
            error_mapper=list_run_groups_error_mapper,
            request_options=request_options,
        )

    async def update_run_group(
        self,
        id_: str,
        *,
        body: RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateRunGroupErrorBody]:
        """Updates the settings of a run group and returns a response with no body if the operation is successful. You
        can update the following settings with UpdateRunGroup: Maximum number of CPUs Run time (measured in minutes)
        Number of GPUs Number of concurrent runs Group name To confirm that the settings have been successfully updated,
        use the ListRunGroups or GetRunGroup API operations to verify that the desired changes have been made.

        Args:
            id_: The group's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runGroup/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunGroupRequestUpdateRunGroup | RunGroupRequestUpdateRunGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_run_group_error_mapper,
            request_options=request_options,
        )
