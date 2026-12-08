from __future__ import annotations

from typing import Any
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
from ..errors.cancel_run_batch_error import CancelRunBatchErrorBody, cancel_run_batch_error_mapper
from ..errors.delete_batch_error import DeleteBatchErrorBody, delete_batch_error_mapper
from ..errors.delete_run_batch_error import DeleteRunBatchErrorBody, delete_run_batch_error_mapper
from ..errors.get_batch_error import GetBatchErrorBody, get_batch_error_mapper
from ..errors.list_batch_error import ListBatchErrorBody, list_batch_error_mapper
from ..errors.start_run_batch_error import StartRunBatchErrorBody, start_run_batch_error_mapper
from ..models.get_batch_response import GetBatchResponse
from ..models.list_batch_response import ListBatchResponse
from ..models.run_batch_cancel_request import RunBatchCancelRequest, RunBatchCancelRequestDict
from ..models.run_batch_delete_request import RunBatchDeleteRequest, RunBatchDeleteRequestDict
from ..models.run_batch_request import RunBatchRequest, RunBatchRequestDict
from ..models.start_run_batch_response import StartRunBatchResponse
from ..server.server import Server


class Runbatch:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RunbatchWithRawResponse(client, server, auth)

    def cancel_run_batch(
        self,
        *,
        body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels all runs within a specified batch. This operation prevents not-yet-submitted runs from starting and
        submits CancelRun requests for runs that have already started. Cancel is only allowed on batches in PENDING,
        SUBMITTING, or INPROGRESS state. Cancel operations are non-atomic and may be partially successful. Use GetBatch
        to review successfulCancelSubmissionCount and failedCancelSubmissionCount in the submissionSummary. Only one
        cancel or delete operation per batch is allowed at a time.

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
        return unwrap(self._with_raw_response.cancel_run_batch(body=body, request_options=request_options))

    def delete_batch(self, batch_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a run batch resource and its associated metadata. This operation does not delete the individual
        workflow runs. To delete the runs, call DeleteRunBatch before calling DeleteBatch. DeleteBatch requires the
        batch to be in a terminal state: PROCESSED, FAILED, CANCELLED, RUNS_DELETE_FAILED, or RUNS_DELETED. After
        DeleteBatch completes, the batch metadata is no longer accessible. You cannot call GetBatch, ListRunsInBatch,
        DeleteRunBatch, or CancelRunBatch on a deleted batch.

        Args:
            batch_id: The identifier portion of the run batch ARN.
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
        return unwrap(self._with_raw_response.delete_batch(batch_id, request_options=request_options))

    def delete_run_batch(
        self,
        *,
        body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the individual workflow runs within a batch. This operation is separate from DeleteBatch, which
        removes the batch metadata. Delete is only allowed on batches in PROCESSED or CANCELLED state. Delete operations
        are non-atomic and may be partially successful. Use GetBatch to review successfulDeleteSubmissionCount and
        failedDeleteSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed
        at a time.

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
        return unwrap(self._with_raw_response.delete_run_batch(body=body, request_options=request_options))

    def get_batch(self, batch_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetBatchResponse:
        """Retrieves details and current status for a specific run batch, including submission progress and run
        execution counts.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_batch(batch_id, request_options=request_options))

    def list_batch(
        self,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        status: str | None = None,
        name: str | None = None,
        run_group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBatchResponse:
        """Returns a list of run batches in your account, with optional filtering by status, name, or run group. Results
        are paginated. Only one filter per call is supported.

        Args:
            max_items: The maximum number of batches to return. If not specified, defaults to 100.
            starting_token: A pagination token returned from a prior ListBatch call.
            status: Filter batches by status.
            name: Filter batches by name.
            run_group_id: Filter batches by run group ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | RequestTimeoutException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_batch(
                max_items=max_items,
                starting_token=starting_token,
                status=status,
                name=name,
                run_group_id=run_group_id,
                request_options=request_options,
            ),
        )

    def start_run_batch(
        self,
        *,
        body: RunBatchRequest | RunBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartRunBatchResponse:
        """Starts a batch of workflow runs. You can group up to 100,000 runs into a single batch that share a common
        configuration defined in defaultRunSetting. Per-run overrides can be provided either inline via inlineSettings
        (up to 100 runs) or via a JSON file stored in Amazon S3 via s3UriSettings (up to 100,000 runs). StartRunBatch
        validates common fields synchronously and returns immediately with a batch ID and status CREATING. The batch
        transitions to PENDING once initial setup completes. Runs are then submitted gradually and asynchronously at a
        rate governed by your StartRun throughput quota.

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
        return unwrap(self._with_raw_response.start_run_batch(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RunbatchWithRawResponse:
        return self._with_raw_response


class AsyncRunbatch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRunbatchWithRawResponse(client, server, auth)

    async def cancel_run_batch(
        self,
        *,
        body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels all runs within a specified batch. This operation prevents not-yet-submitted runs from starting and
        submits CancelRun requests for runs that have already started. Cancel is only allowed on batches in PENDING,
        SUBMITTING, or INPROGRESS state. Cancel operations are non-atomic and may be partially successful. Use GetBatch
        to review successfulCancelSubmissionCount and failedCancelSubmissionCount in the submissionSummary. Only one
        cancel or delete operation per batch is allowed at a time.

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
        return unwrap(await self._with_raw_response.cancel_run_batch(body=body, request_options=request_options))

    async def delete_batch(self, batch_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a run batch resource and its associated metadata. This operation does not delete the individual
        workflow runs. To delete the runs, call DeleteRunBatch before calling DeleteBatch. DeleteBatch requires the
        batch to be in a terminal state: PROCESSED, FAILED, CANCELLED, RUNS_DELETE_FAILED, or RUNS_DELETED. After
        DeleteBatch completes, the batch metadata is no longer accessible. You cannot call GetBatch, ListRunsInBatch,
        DeleteRunBatch, or CancelRunBatch on a deleted batch.

        Args:
            batch_id: The identifier portion of the run batch ARN.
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
        return unwrap(await self._with_raw_response.delete_batch(batch_id, request_options=request_options))

    async def delete_run_batch(
        self,
        *,
        body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the individual workflow runs within a batch. This operation is separate from DeleteBatch, which
        removes the batch metadata. Delete is only allowed on batches in PROCESSED or CANCELLED state. Delete operations
        are non-atomic and may be partially successful. Use GetBatch to review successfulDeleteSubmissionCount and
        failedDeleteSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed
        at a time.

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
        return unwrap(await self._with_raw_response.delete_run_batch(body=body, request_options=request_options))

    async def get_batch(
        self, batch_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBatchResponse:
        """Retrieves details and current status for a specific run batch, including submission progress and run
        execution counts.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_batch(batch_id, request_options=request_options))

    async def list_batch(
        self,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        status: str | None = None,
        name: str | None = None,
        run_group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBatchResponse:
        """Returns a list of run batches in your account, with optional filtering by status, name, or run group. Results
        are paginated. Only one filter per call is supported.

        Args:
            max_items: The maximum number of batches to return. If not specified, defaults to 100.
            starting_token: A pagination token returned from a prior ListBatch call.
            status: Filter batches by status.
            name: Filter batches by name.
            run_group_id: Filter batches by run group ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | RequestTimeoutException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_batch(
                max_items=max_items,
                starting_token=starting_token,
                status=status,
                name=name,
                run_group_id=run_group_id,
                request_options=request_options,
            ),
        )

    async def start_run_batch(
        self,
        *,
        body: RunBatchRequest | RunBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartRunBatchResponse:
        """Starts a batch of workflow runs. You can group up to 100,000 runs into a single batch that share a common
        configuration defined in defaultRunSetting. Per-run overrides can be provided either inline via inlineSettings
        (up to 100 runs) or via a JSON file stored in Amazon S3 via s3UriSettings (up to 100,000 runs). StartRunBatch
        validates common fields synchronously and returns immediately with a batch ID and status CREATING. The batch
        transitions to PENDING once initial setup completes. Runs are then submitted gradually and asynchronously at a
        rate governed by your StartRun throughput quota.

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
        return unwrap(await self._with_raw_response.start_run_batch(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRunbatchWithRawResponse:
        return self._with_raw_response


class RunbatchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_run_batch(
        self,
        *,
        body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelRunBatchErrorBody]:
        """Cancels all runs within a specified batch. This operation prevents not-yet-submitted runs from starting and
        submits CancelRun requests for runs that have already started. Cancel is only allowed on batches in PENDING,
        SUBMITTING, or INPROGRESS state. Cancel operations are non-atomic and may be partially successful. Use GetBatch
        to review successfulCancelSubmissionCount and failedCancelSubmissionCount in the submissionSummary. Only one
        cancel or delete operation per batch is allowed at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchCancelRequest | RunBatchCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_run_batch_error_mapper,
            request_options=request_options,
        )

    def delete_batch(
        self, batch_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteBatchErrorBody]:
        """Deletes a run batch resource and its associated metadata. This operation does not delete the individual
        workflow runs. To delete the runs, call DeleteRunBatch before calling DeleteBatch. DeleteBatch requires the
        batch to be in a terminal state: PROCESSED, FAILED, CANCELLED, RUNS_DELETE_FAILED, or RUNS_DELETED. After
        DeleteBatch completes, the batch metadata is no longer accessible. You cannot call GetBatch, ListRunsInBatch,
        DeleteRunBatch, or CancelRunBatch on a deleted batch.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runBatch/{batchId}"),
            path_params=[param[str]("batchId", batch_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_batch_error_mapper,
            request_options=request_options,
        )

    def delete_run_batch(
        self,
        *,
        body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRunBatchErrorBody]:
        """Deletes the individual workflow runs within a batch. This operation is separate from DeleteBatch, which
        removes the batch metadata. Delete is only allowed on batches in PROCESSED or CANCELLED state. Delete operations
        are non-atomic and may be partially successful. Use GetBatch to review successfulDeleteSubmissionCount and
        failedDeleteSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed
        at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchDeleteRequest | RunBatchDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_run_batch_error_mapper,
            request_options=request_options,
        )

    def get_batch(
        self, batch_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchResponse, GetBatchErrorBody]:
        """Retrieves details and current status for a specific run batch, including submission progress and run
        execution counts.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch/{batchId}"),
            path_params=[param[str]("batchId", batch_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBatchResponse],
            error_mapper=get_batch_error_mapper,
            request_options=request_options,
        )

    def list_batch(
        self,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        status: str | None = None,
        name: str | None = None,
        run_group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchResponse, ListBatchErrorBody]:
        """Returns a list of run batches in your account, with optional filtering by status, name, or run group. Results
        are paginated. Only one filter per call is supported.

        Args:
            max_items: The maximum number of batches to return. If not specified, defaults to 100.
            starting_token: A pagination token returned from a prior ListBatch call.
            status: Filter batches by status.
            name: Filter batches by name.
            run_group_id: Filter batches by run group ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch"),
            query_params=[
                param[int | None]("maxItems", max_items),
                param[str | None]("startingToken", starting_token),
                param[str | None]("status", status),
                param[str | None]("name", name),
                param[str | None]("runGroupId", run_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBatchResponse],
            error_mapper=list_batch_error_mapper,
            request_options=request_options,
        )

    def start_run_batch(
        self,
        *,
        body: RunBatchRequest | RunBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRunBatchResponse, StartRunBatchErrorBody]:
        """Starts a batch of workflow runs. You can group up to 100,000 runs into a single batch that share a common
        configuration defined in defaultRunSetting. Per-run overrides can be provided either inline via inlineSettings
        (up to 100 runs) or via a JSON file stored in Amazon S3 via s3UriSettings (up to 100,000 runs). StartRunBatch
        validates common fields synchronously and returns immediately with a batch ID and status CREATING. The batch
        transitions to PENDING once initial setup completes. Runs are then submitted gradually and asynchronously at a
        rate governed by your StartRun throughput quota.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchRequest | RunBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartRunBatchResponse],
            error_mapper=start_run_batch_error_mapper,
            request_options=request_options,
        )


class AsyncRunbatchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_run_batch(
        self,
        *,
        body: RunBatchCancelRequest | RunBatchCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelRunBatchErrorBody]:
        """Cancels all runs within a specified batch. This operation prevents not-yet-submitted runs from starting and
        submits CancelRun requests for runs that have already started. Cancel is only allowed on batches in PENDING,
        SUBMITTING, or INPROGRESS state. Cancel operations are non-atomic and may be partially successful. Use GetBatch
        to review successfulCancelSubmissionCount and failedCancelSubmissionCount in the submissionSummary. Only one
        cancel or delete operation per batch is allowed at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchCancelRequest | RunBatchCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_run_batch_error_mapper,
            request_options=request_options,
        )

    async def delete_batch(
        self, batch_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteBatchErrorBody]:
        """Deletes a run batch resource and its associated metadata. This operation does not delete the individual
        workflow runs. To delete the runs, call DeleteRunBatch before calling DeleteBatch. DeleteBatch requires the
        batch to be in a terminal state: PROCESSED, FAILED, CANCELLED, RUNS_DELETE_FAILED, or RUNS_DELETED. After
        DeleteBatch completes, the batch metadata is no longer accessible. You cannot call GetBatch, ListRunsInBatch,
        DeleteRunBatch, or CancelRunBatch on a deleted batch.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/runBatch/{batchId}"),
            path_params=[param[str]("batchId", batch_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_batch_error_mapper,
            request_options=request_options,
        )

    async def delete_run_batch(
        self,
        *,
        body: RunBatchDeleteRequest | RunBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRunBatchErrorBody]:
        """Deletes the individual workflow runs within a batch. This operation is separate from DeleteBatch, which
        removes the batch metadata. Delete is only allowed on batches in PROCESSED or CANCELLED state. Delete operations
        are non-atomic and may be partially successful. Use GetBatch to review successfulDeleteSubmissionCount and
        failedDeleteSubmissionCount in the submissionSummary. Only one cancel or delete operation per batch is allowed
        at a time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchDeleteRequest | RunBatchDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_run_batch_error_mapper,
            request_options=request_options,
        )

    async def get_batch(
        self, batch_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBatchResponse, GetBatchErrorBody]:
        """Retrieves details and current status for a specific run batch, including submission progress and run
        execution counts.

        Args:
            batch_id: The identifier portion of the run batch ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch/{batchId}"),
            path_params=[param[str]("batchId", batch_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBatchResponse],
            error_mapper=get_batch_error_mapper,
            request_options=request_options,
        )

    async def list_batch(
        self,
        *,
        max_items: int | None = None,
        starting_token: str | None = None,
        status: str | None = None,
        name: str | None = None,
        run_group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBatchResponse, ListBatchErrorBody]:
        """Returns a list of run batches in your account, with optional filtering by status, name, or run group. Results
        are paginated. Only one filter per call is supported.

        Args:
            max_items: The maximum number of batches to return. If not specified, defaults to 100.
            starting_token: A pagination token returned from a prior ListBatch call.
            status: Filter batches by status.
            name: Filter batches by name.
            run_group_id: Filter batches by run group ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runBatch"),
            query_params=[
                param[int | None]("maxItems", max_items),
                param[str | None]("startingToken", starting_token),
                param[str | None]("status", status),
                param[str | None]("name", name),
                param[str | None]("runGroupId", run_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBatchResponse],
            error_mapper=list_batch_error_mapper,
            request_options=request_options,
        )

    async def start_run_batch(
        self,
        *,
        body: RunBatchRequest | RunBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartRunBatchResponse, StartRunBatchErrorBody]:
        """Starts a batch of workflow runs. You can group up to 100,000 runs into a single batch that share a common
        configuration defined in defaultRunSetting. Per-run overrides can be provided either inline via inlineSettings
        (up to 100 runs) or via a JSON file stored in Amazon S3 via s3UriSettings (up to 100,000 runs). StartRunBatch
        validates common fields synchronously and returns immediately with a batch ID and status CREATING. The batch
        transitions to PENDING once initial setup completes. Runs are then submitted gradually and asynchronously at a
        rate governed by your StartRun throughput quota.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runBatch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RunBatchRequest | RunBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartRunBatchResponse],
            error_mapper=start_run_batch_error_mapper,
            request_options=request_options,
        )
