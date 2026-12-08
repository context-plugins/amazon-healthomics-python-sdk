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
from ..errors.cancel_run_error import CancelRunErrorBody, cancel_run_error_mapper
from ..errors.delete_run_error import DeleteRunErrorBody, delete_run_error_mapper
from ..errors.get_run_error import GetRunErrorBody, get_run_error_mapper
from ..errors.get_run_task_error import GetRunTaskErrorBody, get_run_task_error_mapper
from ..errors.list_run_tasks_error import ListRunTasksErrorBody, list_run_tasks_error_mapper
from ..errors.list_runs_error import ListRunsErrorBody, list_runs_error_mapper
from ..errors.list_runs_in_batch_error import ListRunsInBatchErrorBody, list_runs_in_batch_error_mapper
from ..errors.start_run_error import StartRunErrorBody, start_run_error_mapper
from ..models.get_run_response import GetRunResponse
from ..models.get_run_task_response import GetRunTaskResponse
from ..models.list_run_tasks_response import ListRunTasksResponse
from ..models.list_runs_in_batch_response import ListRunsInBatchResponse
from ..models.list_runs_response import ListRunsResponse
from ..models.run_request import RunRequest, RunRequestDict
from ..models.start_run_response import StartRunResponse
from ..server.server import Server


class Run:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RunWithRawResponse(client, server, auth)

    def cancel_run(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Cancels a run using its ID and returns a response with no body if the operation is successful. To confirm
        that the run has been cancelled, use the ListRuns API operation to check that it is no longer listed.

        Args:
            id_: The run's ID.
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
        return unwrap(self._with_raw_response.cancel_run(id_, request_options=request_options))

    def delete_run(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a run and returns a response with no body if the operation is successful. You can only delete a run
        that has reached a COMPLETED, FAILED, or CANCELLED stage. A completed run has delivered an output, or was
        cancelled and resulted in no output. When you delete a run, only the metadata associated with the run is
        deleted. The run outputs remain in Amazon S3 and logs remain in CloudWatch. To verify that the workflow is
        deleted: Use ListRuns to confirm the workflow no longer appears in the list. Use GetRun to verify the workflow
        cannot be found.

        Args:
            id_: The run's ID.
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
        return unwrap(self._with_raw_response.delete_run(id_, request_options=request_options))

    def get_run(
        self, id_: str, *, export: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetRunResponse:
        """Gets detailed information about a specific run using its ID. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If
        GetRun does not return the requested run, you can find all run logs in the CloudWatch logs. For more information
        about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The run's ID.
            export: The run's export format.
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
        return unwrap(self._with_raw_response.get_run(id_, export=export, request_options=request_options))

    def get_run_task(
        self, id_: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRunTaskResponse:
        """Gets detailed information about a run task using its ID.

        Args:
            id_: The workflow run ID.
            task_id: The task's ID.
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
        return unwrap(self._with_raw_response.get_run_task(id_, task_id, request_options=request_options))

    def list_run_tasks(
        self,
        id_: str,
        *,
        status: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRunTasksResponse:
        """Returns a list of tasks and status information within their specified run. Use this operation to monitor runs
        and to identify which specific tasks have failed.

        Args:
            id_: The run's ID.
            status: Filter the list by status.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run tasks to return in one page of results.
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
            self._with_raw_response.list_run_tasks(
                id_,
                status=status,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_runs(
        self,
        *,
        name: str | None = None,
        run_group_id: str | None = None,
        batch_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRunsResponse:
        """Retrieves a list of runs and returns each run's metadata and status. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If the
        ListRuns response doesn't include specific runs that you expected, you can find all run logs in the CloudWatch
        logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            name: Filter the list by run name.
            run_group_id: Filter the list by run group ID.
            batch_id: Filter by batch ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of runs to return in one page of results.
            status: The status of a run.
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
            self._with_raw_response.list_runs(
                name=name,
                run_group_id=run_group_id,
                batch_id=batch_id,
                starting_token=starting_token,
                max_results=max_results,
                status=status,
                request_options=request_options,
            ),
        )

    def list_runs_in_batch(
        self,
        batch_id: str,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        submission_status: str | None = None,
        run_setting_id: str | None = None,
        run_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRunsInBatchResponse:
        """Returns a paginated list of individual workflow runs within a specific batch. Use this operation to map each
        runSettingId to its HealthOmics-generated runId, and to check the submission status of each run. Only one filter
        per call is supported.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            max_items: The maximum number of runs to return.
            starting_token: A pagination token returned from a prior ListRunsInBatch call.
            submission_status: Filter runs by submission status.
            run_setting_id: Filter runs by the customer-provided run setting ID.
            run_id: Filter runs by the HealthOmics-generated run ID.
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
            self._with_raw_response.list_runs_in_batch(
                batch_id,
                max_items=max_items,
                starting_token=starting_token,
                submission_status=submission_status,
                run_setting_id=run_setting_id,
                run_id=run_id,
                request_options=request_options,
            ),
        )

    def start_run(
        self, *, body: RunRequest | RunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> StartRunResponse:
        """Starts a new run and returns details about the run, or duplicates an existing run. A run is a single
        invocation of a workflow. If you provide request IDs, Amazon Web Services HealthOmics identifies duplicate
        requests and starts the run only once. Monitor the progress of the run by calling the GetRun API operation. To
        start a new run, the following inputs are required: A service role ARN (roleArn). The run's workflow ID
        (workflowId, not the uuid or runId). An Amazon S3 location (outputUri) where the run outputs will be saved. All
        required workflow parameters (parameter), which can include optional parameters from the parameter template. The
        run cannot include any parameters that are not defined in the parameter template. To see all possible
        parameters, use the GetRun API operation. For runs with a STATIC (default) storage type, specify the required
        storage capacity (in gibibytes). A storage capacity value is not required for runs that use DYNAMIC storage.
        StartRun can also duplicate an existing run using the run's default values. You can modify these default values
        and/or add other optional inputs. To duplicate a run, the following inputs are required: A service role ARN
        (roleArn).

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
        return unwrap(self._with_raw_response.start_run(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RunWithRawResponse:
        return self._with_raw_response


class AsyncRun:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRunWithRawResponse(client, server, auth)

    async def cancel_run(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Cancels a run using its ID and returns a response with no body if the operation is successful. To confirm
        that the run has been cancelled, use the ListRuns API operation to check that it is no longer listed.

        Args:
            id_: The run's ID.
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
        return unwrap(await self._with_raw_response.cancel_run(id_, request_options=request_options))

    async def delete_run(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a run and returns a response with no body if the operation is successful. You can only delete a run
        that has reached a COMPLETED, FAILED, or CANCELLED stage. A completed run has delivered an output, or was
        cancelled and resulted in no output. When you delete a run, only the metadata associated with the run is
        deleted. The run outputs remain in Amazon S3 and logs remain in CloudWatch. To verify that the workflow is
        deleted: Use ListRuns to confirm the workflow no longer appears in the list. Use GetRun to verify the workflow
        cannot be found.

        Args:
            id_: The run's ID.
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
        return unwrap(await self._with_raw_response.delete_run(id_, request_options=request_options))

    async def get_run(
        self, id_: str, *, export: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRunResponse:
        """Gets detailed information about a specific run using its ID. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If
        GetRun does not return the requested run, you can find all run logs in the CloudWatch logs. For more information
        about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The run's ID.
            export: The run's export format.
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
        return unwrap(await self._with_raw_response.get_run(id_, export=export, request_options=request_options))

    async def get_run_task(
        self, id_: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRunTaskResponse:
        """Gets detailed information about a run task using its ID.

        Args:
            id_: The workflow run ID.
            task_id: The task's ID.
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
        return unwrap(await self._with_raw_response.get_run_task(id_, task_id, request_options=request_options))

    async def list_run_tasks(
        self,
        id_: str,
        *,
        status: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRunTasksResponse:
        """Returns a list of tasks and status information within their specified run. Use this operation to monitor runs
        and to identify which specific tasks have failed.

        Args:
            id_: The run's ID.
            status: Filter the list by status.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run tasks to return in one page of results.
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
            await self._with_raw_response.list_run_tasks(
                id_,
                status=status,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_runs(
        self,
        *,
        name: str | None = None,
        run_group_id: str | None = None,
        batch_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRunsResponse:
        """Retrieves a list of runs and returns each run's metadata and status. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If the
        ListRuns response doesn't include specific runs that you expected, you can find all run logs in the CloudWatch
        logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            name: Filter the list by run name.
            run_group_id: Filter the list by run group ID.
            batch_id: Filter by batch ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of runs to return in one page of results.
            status: The status of a run.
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
            await self._with_raw_response.list_runs(
                name=name,
                run_group_id=run_group_id,
                batch_id=batch_id,
                starting_token=starting_token,
                max_results=max_results,
                status=status,
                request_options=request_options,
            ),
        )

    async def list_runs_in_batch(
        self,
        batch_id: str,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        submission_status: str | None = None,
        run_setting_id: str | None = None,
        run_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRunsInBatchResponse:
        """Returns a paginated list of individual workflow runs within a specific batch. Use this operation to map each
        runSettingId to its HealthOmics-generated runId, and to check the submission status of each run. Only one filter
        per call is supported.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            max_items: The maximum number of runs to return.
            starting_token: A pagination token returned from a prior ListRunsInBatch call.
            submission_status: Filter runs by submission status.
            run_setting_id: Filter runs by the customer-provided run setting ID.
            run_id: Filter runs by the HealthOmics-generated run ID.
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
            await self._with_raw_response.list_runs_in_batch(
                batch_id,
                max_items=max_items,
                starting_token=starting_token,
                submission_status=submission_status,
                run_setting_id=run_setting_id,
                run_id=run_id,
                request_options=request_options,
            ),
        )

    async def start_run(
        self,
        *,
        body: RunRequest | RunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartRunResponse:
        """Starts a new run and returns details about the run, or duplicates an existing run. A run is a single
        invocation of a workflow. If you provide request IDs, Amazon Web Services HealthOmics identifies duplicate
        requests and starts the run only once. Monitor the progress of the run by calling the GetRun API operation. To
        start a new run, the following inputs are required: A service role ARN (roleArn). The run's workflow ID
        (workflowId, not the uuid or runId). An Amazon S3 location (outputUri) where the run outputs will be saved. All
        required workflow parameters (parameter), which can include optional parameters from the parameter template. The
        run cannot include any parameters that are not defined in the parameter template. To see all possible
        parameters, use the GetRun API operation. For runs with a STATIC (default) storage type, specify the required
        storage capacity (in gibibytes). A storage capacity value is not required for runs that use DYNAMIC storage.
        StartRun can also duplicate an existing run using the run's default values. You can modify these default values
        and/or add other optional inputs. To duplicate a run, the following inputs are required: A service role ARN
        (roleArn).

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
        return unwrap(await self._with_raw_response.start_run(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRunWithRawResponse:
        return self._with_raw_response


class RunWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_run(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelRunErrorBody]:
        """Cancels a run using its ID and returns a response with no body if the operation is successful. To confirm
        that the run has been cancelled, use the ListRuns API operation to check that it is no longer listed.

        Args:
            id_: The run's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/run/{id}/cancel"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=cancel_run_error_mapper,
            request_options=request_options,
        )

    def delete_run(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunErrorBody]:
        """Deletes a run and returns a response with no body if the operation is successful. You can only delete a run
        that has reached a COMPLETED, FAILED, or CANCELLED stage. A completed run has delivered an output, or was
        cancelled and resulted in no output. When you delete a run, only the metadata associated with the run is
        deleted. The run outputs remain in Amazon S3 and logs remain in CloudWatch. To verify that the workflow is
        deleted: Use ListRuns to confirm the workflow no longer appears in the list. Use GetRun to verify the workflow
        cannot be found.

        Args:
            id_: The run's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/run/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_run_error_mapper,
            request_options=request_options,
        )

    def get_run(
        self, id_: str, *, export: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunResponse, GetRunErrorBody]:
        """Gets detailed information about a specific run using its ID. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If
        GetRun does not return the requested run, you can find all run logs in the CloudWatch logs. For more information
        about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The run's ID.
            export: The run's export format.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("export", export)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRunResponse],
            error_mapper=get_run_error_mapper,
            request_options=request_options,
        )

    def get_run_task(
        self, id_: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunTaskResponse, GetRunTaskErrorBody]:
        """Gets detailed information about a run task using its ID.

        Args:
            id_: The workflow run ID.
            task_id: The task's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}/task/{taskId}"),
            path_params=[param[str]("id", id_), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRunTaskResponse],
            error_mapper=get_run_task_error_mapper,
            request_options=request_options,
        )

    def list_run_tasks(
        self,
        id_: str,
        *,
        status: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunTasksResponse, ListRunTasksErrorBody]:
        """Returns a list of tasks and status information within their specified run. Use this operation to monitor runs
        and to identify which specific tasks have failed.

        Args:
            id_: The run's ID.
            status: Filter the list by status.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run tasks to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}/task"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRunTasksResponse],
            error_mapper=list_run_tasks_error_mapper,
            request_options=request_options,
        )

    def list_runs(
        self,
        *,
        name: str | None = None,
        run_group_id: str | None = None,
        batch_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunsResponse, ListRunsErrorBody]:
        """Retrieves a list of runs and returns each run's metadata and status. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If the
        ListRuns response doesn't include specific runs that you expected, you can find all run logs in the CloudWatch
        logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            name: Filter the list by run name.
            run_group_id: Filter the list by run group ID.
            batch_id: Filter by batch ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of runs to return in one page of results.
            status: The status of a run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run"),
            query_params=[
                param[str | None]("name", name),
                param[str | None]("runGroupId", run_group_id),
                param[str | None]("batchId", batch_id),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRunsResponse],
            error_mapper=list_runs_error_mapper,
            request_options=request_options,
        )

    def list_runs_in_batch(
        self,
        batch_id: str,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        submission_status: str | None = None,
        run_setting_id: str | None = None,
        run_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunsInBatchResponse, ListRunsInBatchErrorBody]:
        """Returns a paginated list of individual workflow runs within a specific batch. Use this operation to map each
        runSettingId to its HealthOmics-generated runId, and to check the submission status of each run. Only one filter
        per call is supported.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            max_items: The maximum number of runs to return.
            starting_token: A pagination token returned from a prior ListRunsInBatch call.
            submission_status: Filter runs by submission status.
            run_setting_id: Filter runs by the customer-provided run setting ID.
            run_id: Filter runs by the HealthOmics-generated run ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch/{batchId}/run"),
            path_params=[param[str]("batchId", batch_id)],
            query_params=[
                param[int | None]("maxItems", max_items),
                param[str | None]("startingToken", starting_token),
                param[str | None]("submissionStatus", submission_status),
                param[str | None]("runSettingId", run_setting_id),
                param[str | None]("runId", run_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRunsInBatchResponse],
            error_mapper=list_runs_in_batch_error_mapper,
            request_options=request_options,
        )

    def start_run(
        self, *, body: RunRequest | RunRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartRunResponse, StartRunErrorBody]:
        """Starts a new run and returns details about the run, or duplicates an existing run. A run is a single
        invocation of a workflow. If you provide request IDs, Amazon Web Services HealthOmics identifies duplicate
        requests and starts the run only once. Monitor the progress of the run by calling the GetRun API operation. To
        start a new run, the following inputs are required: A service role ARN (roleArn). The run's workflow ID
        (workflowId, not the uuid or runId). An Amazon S3 location (outputUri) where the run outputs will be saved. All
        required workflow parameters (parameter), which can include optional parameters from the parameter template. The
        run cannot include any parameters that are not defined in the parameter template. To see all possible
        parameters, use the GetRun API operation. For runs with a STATIC (default) storage type, specify the required
        storage capacity (in gibibytes). A storage capacity value is not required for runs that use DYNAMIC storage.
        StartRun can also duplicate an existing run using the run's default values. You can modify these default values
        and/or add other optional inputs. To duplicate a run, the following inputs are required: A service role ARN
        (roleArn).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunRequest | RunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartRunResponse],
            error_mapper=start_run_error_mapper,
            request_options=request_options,
        )


class AsyncRunWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_run(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelRunErrorBody]:
        """Cancels a run using its ID and returns a response with no body if the operation is successful. To confirm
        that the run has been cancelled, use the ListRuns API operation to check that it is no longer listed.

        Args:
            id_: The run's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/run/{id}/cancel"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=cancel_run_error_mapper,
            request_options=request_options,
        )

    async def delete_run(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRunErrorBody]:
        """Deletes a run and returns a response with no body if the operation is successful. You can only delete a run
        that has reached a COMPLETED, FAILED, or CANCELLED stage. A completed run has delivered an output, or was
        cancelled and resulted in no output. When you delete a run, only the metadata associated with the run is
        deleted. The run outputs remain in Amazon S3 and logs remain in CloudWatch. To verify that the workflow is
        deleted: Use ListRuns to confirm the workflow no longer appears in the list. Use GetRun to verify the workflow
        cannot be found.

        Args:
            id_: The run's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/run/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_run_error_mapper,
            request_options=request_options,
        )

    async def get_run(
        self, id_: str, *, export: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunResponse, GetRunErrorBody]:
        """Gets detailed information about a specific run using its ID. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If
        GetRun does not return the requested run, you can find all run logs in the CloudWatch logs. For more information
        about viewing the run logs, see CloudWatch logs in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The run's ID.
            export: The run's export format.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("export", export)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRunResponse],
            error_mapper=get_run_error_mapper,
            request_options=request_options,
        )

    async def get_run_task(
        self, id_: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRunTaskResponse, GetRunTaskErrorBody]:
        """Gets detailed information about a run task using its ID.

        Args:
            id_: The workflow run ID.
            task_id: The task's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}/task/{taskId}"),
            path_params=[param[str]("id", id_), param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRunTaskResponse],
            error_mapper=get_run_task_error_mapper,
            request_options=request_options,
        )

    async def list_run_tasks(
        self,
        id_: str,
        *,
        status: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunTasksResponse, ListRunTasksErrorBody]:
        """Returns a list of tasks and status information within their specified run. Use this operation to monitor runs
        and to identify which specific tasks have failed.

        Args:
            id_: The run's ID.
            status: Filter the list by status.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of run tasks to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run/{id}/task"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("status", status),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRunTasksResponse],
            error_mapper=list_run_tasks_error_mapper,
            request_options=request_options,
        )

    async def list_runs(
        self,
        *,
        name: str | None = None,
        run_group_id: str | None = None,
        batch_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        status: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunsResponse, ListRunsErrorBody]:
        """Retrieves a list of runs and returns each run's metadata and status. Amazon Web Services HealthOmics stores a
        configurable number of runs, as determined by service limits, that are available to the console and API. If the
        ListRuns response doesn't include specific runs that you expected, you can find all run logs in the CloudWatch
        logs. For more information about viewing the run logs, see CloudWatch logs in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            name: Filter the list by run name.
            run_group_id: Filter the list by run group ID.
            batch_id: Filter by batch ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of runs to return in one page of results.
            status: The status of a run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/run"),
            query_params=[
                param[str | None]("name", name),
                param[str | None]("runGroupId", run_group_id),
                param[str | None]("batchId", batch_id),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRunsResponse],
            error_mapper=list_runs_error_mapper,
            request_options=request_options,
        )

    async def list_runs_in_batch(
        self,
        batch_id: str,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        submission_status: str | None = None,
        run_setting_id: str | None = None,
        run_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRunsInBatchResponse, ListRunsInBatchErrorBody]:
        """Returns a paginated list of individual workflow runs within a specific batch. Use this operation to map each
        runSettingId to its HealthOmics-generated runId, and to check the submission status of each run. Only one filter
        per call is supported.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            max_items: The maximum number of runs to return.
            starting_token: A pagination token returned from a prior ListRunsInBatch call.
            submission_status: Filter runs by submission status.
            run_setting_id: Filter runs by the customer-provided run setting ID.
            run_id: Filter runs by the HealthOmics-generated run ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch/{batchId}/run"),
            path_params=[param[str]("batchId", batch_id)],
            query_params=[
                param[int | None]("maxItems", max_items),
                param[str | None]("startingToken", starting_token),
                param[str | None]("submissionStatus", submission_status),
                param[str | None]("runSettingId", run_setting_id),
                param[str | None]("runId", run_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRunsInBatchResponse],
            error_mapper=list_runs_in_batch_error_mapper,
            request_options=request_options,
        )

    async def start_run(
        self,
        *,
        body: RunRequest | RunRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRunResponse, StartRunErrorBody]:
        """Starts a new run and returns details about the run, or duplicates an existing run. A run is a single
        invocation of a workflow. If you provide request IDs, Amazon Web Services HealthOmics identifies duplicate
        requests and starts the run only once. Monitor the progress of the run by calling the GetRun API operation. To
        start a new run, the following inputs are required: A service role ARN (roleArn). The run's workflow ID
        (workflowId, not the uuid or runId). An Amazon S3 location (outputUri) where the run outputs will be saved. All
        required workflow parameters (parameter), which can include optional parameters from the parameter template. The
        run cannot include any parameters that are not defined in the parameter template. To see all possible
        parameters, use the GetRun API operation. For runs with a STATIC (default) storage type, specify the required
        storage capacity (in gibibytes). A storage capacity value is not required for runs that use DYNAMIC storage.
        StartRun can also duplicate an existing run using the run's default values. You can modify these default values
        and/or add other optional inputs. To duplicate a run, the following inputs are required: A service role ARN
        (roleArn).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/run"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunRequest | RunRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartRunResponse],
            error_mapper=start_run_error_mapper,
            request_options=request_options,
        )
