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
from ..errors.cancel_annotation_import_job_error import (
    CancelAnnotationImportJobErrorBody,
    cancel_annotation_import_job_error_mapper,
)
from ..errors.cancel_variant_import_job_error import (
    CancelVariantImportJobErrorBody,
    cancel_variant_import_job_error_mapper,
)
from ..errors.get_annotation_import_job_error import (
    GetAnnotationImportJobErrorBody,
    get_annotation_import_job_error_mapper,
)
from ..errors.get_variant_import_job_error import GetVariantImportJobErrorBody, get_variant_import_job_error_mapper
from ..errors.list_annotation_import_jobs_error import (
    ListAnnotationImportJobsErrorBody,
    list_annotation_import_jobs_error_mapper,
)
from ..errors.list_variant_import_jobs_error import (
    ListVariantImportJobsErrorBody,
    list_variant_import_jobs_error_mapper,
)
from ..errors.start_annotation_import_job_error import (
    StartAnnotationImportJobErrorBody,
    start_annotation_import_job_error_mapper,
)
from ..errors.start_variant_import_job_error import (
    StartVariantImportJobErrorBody,
    start_variant_import_job_error_mapper,
)
from ..models.get_annotation_import_response import GetAnnotationImportResponse
from ..models.get_variant_import_response import GetVariantImportResponse
from ..models.import_annotation_request import ImportAnnotationRequest, ImportAnnotationRequestDict
from ..models.import_annotations_request import ImportAnnotationsRequest, ImportAnnotationsRequestDict
from ..models.import_variant_request import ImportVariantRequest, ImportVariantRequestDict
from ..models.import_variants_request import ImportVariantsRequest, ImportVariantsRequestDict
from ..models.list_annotation_import_jobs_response import ListAnnotationImportJobsResponse
from ..models.list_variant_import_jobs_response import ListVariantImportJobsResponse
from ..models.start_annotation_import_response import StartAnnotationImportResponse
from ..models.start_variant_import_response import StartVariantImportResponse
from ..server.server import Server


class ImportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportApiWithRawResponse(client, server, auth)

    def cancel_annotation_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels an annotation import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.cancel_annotation_import_job(job_id, request_options=request_options))

    def cancel_variant_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.cancel_variant_import_job(job_id, request_options=request_options))

    def get_annotation_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAnnotationImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation import
        job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_annotation_import_job(job_id, request_options=request_options))

    def get_variant_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVariantImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_variant_import_job(job_id, request_options=request_options))

    def list_annotation_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnnotationImportJobsResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation import jobs.

        Args:
            max_results: The maximum number of jobs to return in one page of results.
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
            self._with_raw_response.list_annotation_import_jobs(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def list_variant_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportVariantsRequest | ImportVariantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVariantImportJobsResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of variant import jobs.

        Args:
            max_results: The maximum number of import jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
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
            self._with_raw_response.list_variant_import_jobs(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def start_annotation_import_job(
        self,
        *,
        body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAnnotationImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts an annotation import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_annotation_import_job(body=body, request_options=request_options))

    def start_variant_import_job(
        self,
        *,
        body: ImportVariantRequest | ImportVariantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartVariantImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts a variant import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_variant_import_job(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportApiWithRawResponse:
        return self._with_raw_response


class AsyncImportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportApiWithRawResponse(client, server, auth)

    async def cancel_annotation_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels an annotation import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_annotation_import_job(job_id, request_options=request_options)
        )

    async def cancel_variant_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_variant_import_job(job_id, request_options=request_options))

    async def get_annotation_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAnnotationImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation import
        job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_annotation_import_job(job_id, request_options=request_options))

    async def get_variant_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVariantImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_variant_import_job(job_id, request_options=request_options))

    async def list_annotation_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnnotationImportJobsResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation import jobs.

        Args:
            max_results: The maximum number of jobs to return in one page of results.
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
            await self._with_raw_response.list_annotation_import_jobs(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def list_variant_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportVariantsRequest | ImportVariantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVariantImportJobsResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of variant import jobs.

        Args:
            max_results: The maximum number of import jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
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
            await self._with_raw_response.list_variant_import_jobs(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def start_annotation_import_job(
        self,
        *,
        body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAnnotationImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts an annotation import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_annotation_import_job(body=body, request_options=request_options)
        )

    async def start_variant_import_job(
        self,
        *,
        body: ImportVariantRequest | ImportVariantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartVariantImportResponse:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts a variant import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_variant_import_job(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncImportApiWithRawResponse:
        return self._with_raw_response


class ImportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_annotation_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels an annotation import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/import/annotation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    def cancel_variant_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/import/variant/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_variant_import_job_error_mapper,
            request_options=request_options,
        )

    def get_annotation_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationImportResponse, GetAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation import
        job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/annotation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnnotationImportResponse],
            error_mapper=get_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    def get_variant_import_job(
        self, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVariantImportResponse, GetVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/variant/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVariantImportResponse],
            error_mapper=get_variant_import_job_error_mapper,
            request_options=request_options,
        )

    def list_annotation_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationImportJobsResponse, ListAnnotationImportJobsErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation import jobs.

        Args:
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/annotations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportAnnotationsRequest | ImportAnnotationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnnotationImportJobsResponse],
            error_mapper=list_annotation_import_jobs_error_mapper,
            request_options=request_options,
        )

    def list_variant_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportVariantsRequest | ImportVariantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVariantImportJobsResponse, ListVariantImportJobsErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of variant import jobs.

        Args:
            max_results: The maximum number of import jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/variants"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVariantsRequest | ImportVariantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVariantImportJobsResponse],
            error_mapper=list_variant_import_jobs_error_mapper,
            request_options=request_options,
        )

    def start_annotation_import_job(
        self,
        *,
        body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAnnotationImportResponse, StartAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts an annotation import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/annotation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportAnnotationRequest | ImportAnnotationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAnnotationImportResponse],
            error_mapper=start_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    def start_variant_import_job(
        self,
        *,
        body: ImportVariantRequest | ImportVariantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartVariantImportResponse, StartVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts a variant import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/variant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVariantRequest | ImportVariantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartVariantImportResponse],
            error_mapper=start_variant_import_job_error_mapper,
            request_options=request_options,
        )


class AsyncImportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_annotation_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels an annotation import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/import/annotation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    async def cancel_variant_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Cancels a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/import/variant/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_variant_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_annotation_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationImportResponse, GetAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about an annotation import
        job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/annotation/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnnotationImportResponse],
            error_mapper=get_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_variant_import_job(
        self, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVariantImportResponse, GetVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Gets information about a variant import job.

        Args:
            job_id: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/variant/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVariantImportResponse],
            error_mapper=get_variant_import_job_error_mapper,
            request_options=request_options,
        )

    async def list_annotation_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportAnnotationsRequest | ImportAnnotationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationImportJobsResponse, ListAnnotationImportJobsErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of annotation import jobs.

        Args:
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/annotations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportAnnotationsRequest | ImportAnnotationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnnotationImportJobsResponse],
            error_mapper=list_annotation_import_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_variant_import_jobs(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ImportVariantsRequest | ImportVariantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVariantImportJobsResponse, ListVariantImportJobsErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Retrieves a list of variant import jobs.

        Args:
            max_results: The maximum number of import jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/variants"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVariantsRequest | ImportVariantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVariantImportJobsResponse],
            error_mapper=list_variant_import_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_annotation_import_job(
        self,
        *,
        body: ImportAnnotationRequest | ImportAnnotationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAnnotationImportResponse, StartAnnotationImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts an annotation import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/annotation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportAnnotationRequest | ImportAnnotationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAnnotationImportResponse],
            error_mapper=start_annotation_import_job_error_mapper,
            request_options=request_options,
        )

    async def start_variant_import_job(
        self,
        *,
        body: ImportVariantRequest | ImportVariantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartVariantImportResponse, StartVariantImportJobErrorBody]:
        """Amazon Web Services HealthOmics variant stores and annotation stores are no longer open to new customers.
        Existing customers can continue to use the service as normal. For more information, see Amazon Web Services
        HealthOmics variant store and annotation store availability change. Starts a variant import job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/variant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVariantRequest | ImportVariantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartVariantImportResponse],
            error_mapper=start_variant_import_job_error_mapper,
            request_options=request_options,
        )
