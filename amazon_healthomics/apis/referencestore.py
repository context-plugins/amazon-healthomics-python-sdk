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
from ..errors.create_reference_store_error import CreateReferenceStoreErrorBody, create_reference_store_error_mapper
from ..errors.delete_reference_error import DeleteReferenceErrorBody, delete_reference_error_mapper
from ..errors.delete_reference_store_error import DeleteReferenceStoreErrorBody, delete_reference_store_error_mapper
from ..errors.get_reference_error import GetReferenceErrorBody, get_reference_error_mapper
from ..errors.get_reference_import_job_error import (
    GetReferenceImportJobErrorBody,
    get_reference_import_job_error_mapper,
)
from ..errors.get_reference_metadata_error import GetReferenceMetadataErrorBody, get_reference_metadata_error_mapper
from ..errors.get_reference_store_error import GetReferenceStoreErrorBody, get_reference_store_error_mapper
from ..errors.list_reference_import_jobs_error import (
    ListReferenceImportJobsErrorBody,
    list_reference_import_jobs_error_mapper,
)
from ..errors.list_reference_stores_error import ListReferenceStoresErrorBody, list_reference_stores_error_mapper
from ..errors.list_references_error import ListReferencesErrorBody, list_references_error_mapper
from ..errors.start_reference_import_job_error import (
    StartReferenceImportJobErrorBody,
    start_reference_import_job_error_mapper,
)
from ..models.create_reference_store_response import CreateReferenceStoreResponse
from ..models.get_reference_import_job_response import GetReferenceImportJobResponse
from ..models.get_reference_metadata_response import GetReferenceMetadataResponse
from ..models.get_reference_response import GetReferenceResponse
from ..models.get_reference_store_response import GetReferenceStoreResponse
from ..models.list_reference_import_jobs_response import ListReferenceImportJobsResponse
from ..models.list_reference_stores_response import ListReferenceStoresResponse
from ..models.list_references_response import ListReferencesResponse
from ..models.referencestore_importjob_request import ReferencestoreImportjobRequest, ReferencestoreImportjobRequestDict
from ..models.referencestore_importjobs_request import (
    ReferencestoreImportjobsRequest,
    ReferencestoreImportjobsRequestDict,
)
from ..models.referencestore_references_request import (
    ReferencestoreReferencesRequest,
    ReferencestoreReferencesRequestDict,
)
from ..models.referencestore_request import ReferencestoreRequest, ReferencestoreRequestDict
from ..models.referencestores_request import ReferencestoresRequest, ReferencestoresRequestDict
from ..models.start_reference_import_job_response import StartReferenceImportJobResponse
from ..server.server import Server


class Referencestore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReferencestoreWithRawResponse(client, server, auth)

    def create_reference_store(
        self,
        *,
        body: ReferencestoreRequest | ReferencestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateReferenceStoreResponse:
        """Creates a reference store and returns metadata in JSON format. Reference stores are used to store reference
        genomes in FASTA format. A reference store is created when the first reference genome is imported. To import
        additional reference genomes from an Amazon S3 bucket, use the StartReferenceImportJob API operation. For more
        information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | RequestTimeoutException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_reference_store(body=body, request_options=request_options))

    def delete_reference(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a reference genome and returns a response with no body if the operation is successful. The read set
        associated with the reference genome must first be deleted before deleting the reference genome. After the
        reference genome is deleted, you can delete the reference store using the DeleteReferenceStore API operation.
        For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_reference(id_, reference_store_id, request_options=request_options)
        )

    def delete_reference_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a reference store and returns a response with no body if the operation is successful. You can only
        delete a reference store when it does not contain any reference genomes. To empty a reference store, use
        DeleteReference. For more information about your workflow status, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_reference_store(id_, request_options=request_options))

    def get_reference(
        self,
        id_: str,
        reference_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        range_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetReferenceResponse:
        """Downloads parts of data from a reference genome and returns the reference file in the same format that it was
        uploaded. For more information, see Creating a HealthOmics reference store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            range_: The range to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RangeNotSatisfiableException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException |
                RangeNotSatisfiableException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_reference(
                id_, reference_store_id, part_number, file=file, range_=range_, request_options=request_options
            ),
        )

    def get_reference_import_job(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReferenceImportJobResponse:
        """Monitors the status of a reference import job. This operation can be called after calling the
        StartReferenceImportJob operation.

        Args:
            id_: The job's ID.
            reference_store_id: The job's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_reference_import_job(id_, reference_store_id, request_options=request_options)
        )

    def get_reference_metadata(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReferenceMetadataResponse:
        """Retrieves metadata for a reference genome. This operation returns the number of parts, part size, and MD5 of
        an entire file. This operation does not return tags. To retrieve the list of tags for a read set, use the
        ListTagsForResource API operation.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_reference_metadata(id_, reference_store_id, request_options=request_options)
        )

    def get_reference_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReferenceStoreResponse:
        """Gets information about a reference store.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_reference_store(id_, request_options=request_options))

    def list_reference_import_jobs(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReferenceImportJobsResponse:
        """Retrieves the metadata of one or more reference import jobs for a reference store.

        Args:
            reference_store_id: The job's reference store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_reference_import_jobs(
                reference_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_reference_stores(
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
            self._with_raw_response.list_reference_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def list_references(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReferencesResponse:
        """Retrieves the metadata of one or more reference genomes in a reference store. For more information, see
        Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            reference_store_id: The references' reference store ID.
            max_results: The maximum number of references to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_references(
                reference_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def start_reference_import_job(
        self,
        reference_store_id: str,
        *,
        body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartReferenceImportJobResponse:
        """Imports a reference genome from Amazon S3 into a specified reference store. You can have multiple reference
        genomes in a reference store. You can only import reference genomes one at a time into each reference store.
        Monitor the status of your reference import job by using the GetReferenceImportJob API operation.

        Args:
            reference_store_id: The job's reference store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_reference_import_job(
                reference_store_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReferencestoreWithRawResponse:
        return self._with_raw_response


class AsyncReferencestore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReferencestoreWithRawResponse(client, server, auth)

    async def create_reference_store(
        self,
        *,
        body: ReferencestoreRequest | ReferencestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateReferenceStoreResponse:
        """Creates a reference store and returns metadata in JSON format. Reference stores are used to store reference
        genomes in FASTA format. A reference store is created when the first reference genome is imported. To import
        additional reference genomes from an Amazon S3 bucket, use the StartReferenceImportJob API operation. For more
        information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | RequestTimeoutException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_reference_store(body=body, request_options=request_options))

    async def delete_reference(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a reference genome and returns a response with no body if the operation is successful. The read set
        associated with the reference genome must first be deleted before deleting the reference genome. After the
        reference genome is deleted, you can delete the reference store using the DeleteReferenceStore API operation.
        For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_reference(id_, reference_store_id, request_options=request_options)
        )

    async def delete_reference_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a reference store and returns a response with no body if the operation is successful. You can only
        delete a reference store when it does not contain any reference genomes. To empty a reference store, use
        DeleteReference. For more information about your workflow status, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_reference_store(id_, request_options=request_options))

    async def get_reference(
        self,
        id_: str,
        reference_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        range_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetReferenceResponse:
        """Downloads parts of data from a reference genome and returns the reference file in the same format that it was
        uploaded. For more information, see Creating a HealthOmics reference store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            range_: The range to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RangeNotSatisfiableException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException |
                RangeNotSatisfiableException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reference(
                id_, reference_store_id, part_number, file=file, range_=range_, request_options=request_options
            ),
        )

    async def get_reference_import_job(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReferenceImportJobResponse:
        """Monitors the status of a reference import job. This operation can be called after calling the
        StartReferenceImportJob operation.

        Args:
            id_: The job's ID.
            reference_store_id: The job's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_reference_import_job(
                id_, reference_store_id, request_options=request_options
            ),
        )

    async def get_reference_metadata(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReferenceMetadataResponse:
        """Retrieves metadata for a reference genome. This operation returns the number of parts, part size, and MD5 of
        an entire file. This operation does not return tags. To retrieve the list of tags for a read set, use the
        ListTagsForResource API operation.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_reference_metadata(
                id_, reference_store_id, request_options=request_options
            ),
        )

    async def get_reference_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReferenceStoreResponse:
        """Gets information about a reference store.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_reference_store(id_, request_options=request_options))

    async def list_reference_import_jobs(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReferenceImportJobsResponse:
        """Retrieves the metadata of one or more reference import jobs for a reference store.

        Args:
            reference_store_id: The job's reference store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_reference_import_jobs(
                reference_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_reference_stores(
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
            await self._with_raw_response.list_reference_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def list_references(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReferencesResponse:
        """Retrieves the metadata of one or more reference genomes in a reference store. For more information, see
        Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            reference_store_id: The references' reference store ID.
            max_results: The maximum number of references to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | RequestTimeoutException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_references(
                reference_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def start_reference_import_job(
        self,
        reference_store_id: str,
        *,
        body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartReferenceImportJobResponse:
        """Imports a reference genome from Amazon S3 into a specified reference store. You can have multiple reference
        genomes in a reference store. You can only import reference genomes one at a time into each reference store.
        Monitor the status of your reference import job by using the GetReferenceImportJob API operation.

        Args:
            reference_store_id: The job's reference store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException RequestTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_reference_import_job(
                reference_store_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReferencestoreWithRawResponse:
        return self._with_raw_response


class ReferencestoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_reference_store(
        self,
        *,
        body: ReferencestoreRequest | ReferencestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateReferenceStoreResponse, CreateReferenceStoreErrorBody]:
        """Creates a reference store and returns metadata in JSON format. Reference stores are used to store reference
        genomes in FASTA format. A reference store is created when the first reference genome is imported. To import
        additional reference genomes from an Amazon S3 bucket, use the StartReferenceImportJob API operation. For more
        information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreRequest | ReferencestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateReferenceStoreResponse],
            error_mapper=create_reference_store_error_mapper,
            request_options=request_options,
        )

    def delete_reference(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReferenceErrorBody]:
        """Deletes a reference genome and returns a response with no body if the operation is successful. The read set
        associated with the reference genome must first be deleted before deleting the reference genome. After the
        reference genome is deleted, you can delete the reference store using the DeleteReferenceStore API operation.
        For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_reference_error_mapper,
            request_options=request_options,
        )

    def delete_reference_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReferenceStoreErrorBody]:
        """Deletes a reference store and returns a response with no body if the operation is successful. You can only
        delete a reference store when it does not contain any reference genomes. To empty a reference store, use
        DeleteReference. For more information about your workflow status, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/referencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_reference_store_error_mapper,
            request_options=request_options,
        )

    def get_reference(
        self,
        id_: str,
        reference_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        range_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetReferenceResponse, GetReferenceErrorBody]:
        """Downloads parts of data from a reference genome and returns the reference file in the same format that it was
        uploaded. For more information, see Creating a HealthOmics reference store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            range_: The range to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int]("partNumber", part_number), param[str | None]("file", file)],
            headers=[param[str | None]("Range", range_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReferenceResponse],
            error_mapper=get_reference_error_mapper,
            request_options=request_options,
        )

    def get_reference_import_job(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceImportJobResponse, GetReferenceImportJobErrorBody]:
        """Monitors the status of a reference import job. This operation can be called after calling the
        StartReferenceImportJob operation.

        Args:
            id_: The job's ID.
            reference_store_id: The job's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReferenceImportJobResponse],
            error_mapper=get_reference_import_job_error_mapper,
            request_options=request_options,
        )

    def get_reference_metadata(
        self, id_: str, reference_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceMetadataResponse, GetReferenceMetadataErrorBody]:
        """Retrieves metadata for a reference genome. This operation returns the number of parts, part size, and MD5 of
        an entire file. This operation does not return tags. To retrieve the list of tags for a read set, use the
        ListTagsForResource API operation.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}/metadata"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReferenceMetadataResponse],
            error_mapper=get_reference_metadata_error_mapper,
            request_options=request_options,
        )

    def get_reference_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceStoreResponse, GetReferenceStoreErrorBody]:
        """Gets information about a reference store.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReferenceStoreResponse],
            error_mapper=get_reference_store_error_mapper,
            request_options=request_options,
        )

    def list_reference_import_jobs(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceImportJobsResponse, ListReferenceImportJobsErrorBody]:
        """Retrieves the metadata of one or more reference import jobs for a reference store.

        Args:
            reference_store_id: The job's reference store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjobs"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReferenceImportJobsResponse],
            error_mapper=list_reference_import_jobs_error_mapper,
            request_options=request_options,
        )

    def list_reference_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceStoresResponse, ListReferenceStoresErrorBody]:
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
            error_mapper=list_reference_stores_error_mapper,
            request_options=request_options,
        )

    def list_references(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferencesResponse, ListReferencesErrorBody]:
        """Retrieves the metadata of one or more reference genomes in a reference store. For more information, see
        Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            reference_store_id: The references' reference store ID.
            max_results: The maximum number of references to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/references"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReferencesResponse],
            error_mapper=list_references_error_mapper,
            request_options=request_options,
        )

    def start_reference_import_job(
        self,
        reference_store_id: str,
        *,
        body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReferenceImportJobResponse, StartReferenceImportJobErrorBody]:
        """Imports a reference genome from Amazon S3 into a specified reference store. You can have multiple reference
        genomes in a reference store. You can only import reference genomes one at a time into each reference store.
        Monitor the status of your reference import job by using the GetReferenceImportJob API operation.

        Args:
            reference_store_id: The job's reference store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjob"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartReferenceImportJobResponse],
            error_mapper=start_reference_import_job_error_mapper,
            request_options=request_options,
        )


class AsyncReferencestoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_reference_store(
        self,
        *,
        body: ReferencestoreRequest | ReferencestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateReferenceStoreResponse, CreateReferenceStoreErrorBody]:
        """Creates a reference store and returns metadata in JSON format. Reference stores are used to store reference
        genomes in FASTA format. A reference store is created when the first reference genome is imported. To import
        additional reference genomes from an Amazon S3 bucket, use the StartReferenceImportJob API operation. For more
        information, see Creating a HealthOmics reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreRequest | ReferencestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateReferenceStoreResponse],
            error_mapper=create_reference_store_error_mapper,
            request_options=request_options,
        )

    async def delete_reference(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReferenceErrorBody]:
        """Deletes a reference genome and returns a response with no body if the operation is successful. The read set
        associated with the reference genome must first be deleted before deleting the reference genome. After the
        reference genome is deleted, you can delete the reference store using the DeleteReferenceStore API operation.
        For more information, see Deleting HealthOmics reference and sequence stores in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_reference_error_mapper,
            request_options=request_options,
        )

    async def delete_reference_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReferenceStoreErrorBody]:
        """Deletes a reference store and returns a response with no body if the operation is successful. You can only
        delete a reference store when it does not contain any reference genomes. To empty a reference store, use
        DeleteReference. For more information about your workflow status, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/referencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_reference_store_error_mapper,
            request_options=request_options,
        )

    async def get_reference(
        self,
        id_: str,
        reference_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        range_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetReferenceResponse, GetReferenceErrorBody]:
        """Downloads parts of data from a reference genome and returns the reference file in the same format that it was
        uploaded. For more information, see Creating a HealthOmics reference store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            range_: The range to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int]("partNumber", part_number), param[str | None]("file", file)],
            headers=[param[str | None]("Range", range_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReferenceResponse],
            error_mapper=get_reference_error_mapper,
            request_options=request_options,
        )

    async def get_reference_import_job(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceImportJobResponse, GetReferenceImportJobErrorBody]:
        """Monitors the status of a reference import job. This operation can be called after calling the
        StartReferenceImportJob operation.

        Args:
            id_: The job's ID.
            reference_store_id: The job's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReferenceImportJobResponse],
            error_mapper=get_reference_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_reference_metadata(
        self, id_: str, reference_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceMetadataResponse, GetReferenceMetadataErrorBody]:
        """Retrieves metadata for a reference genome. This operation returns the number of parts, part size, and MD5 of
        an entire file. This operation does not return tags. To retrieve the list of tags for a read set, use the
        ListTagsForResource API operation.

        Args:
            id_: The reference's ID.
            reference_store_id: The reference's reference store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{referenceStoreId}/reference/{id}/metadata"),
            path_params=[param[str]("id", id_), param[str]("referenceStoreId", reference_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReferenceMetadataResponse],
            error_mapper=get_reference_metadata_error_mapper,
            request_options=request_options,
        )

    async def get_reference_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReferenceStoreResponse, GetReferenceStoreErrorBody]:
        """Gets information about a reference store.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/referencestore/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReferenceStoreResponse],
            error_mapper=get_reference_store_error_mapper,
            request_options=request_options,
        )

    async def list_reference_import_jobs(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceImportJobsResponse, ListReferenceImportJobsErrorBody]:
        """Retrieves the metadata of one or more reference import jobs for a reference store.

        Args:
            reference_store_id: The job's reference store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjobs"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreImportjobsRequest | ReferencestoreImportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReferenceImportJobsResponse],
            error_mapper=list_reference_import_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_reference_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoresRequest | ReferencestoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferenceStoresResponse, ListReferenceStoresErrorBody]:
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
            error_mapper=list_reference_stores_error_mapper,
            request_options=request_options,
        )

    async def list_references(
        self,
        reference_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReferencesResponse, ListReferencesErrorBody]:
        """Retrieves the metadata of one or more reference genomes in a reference store. For more information, see
        Creating a reference store in the Amazon Web Services HealthOmics User Guide.

        Args:
            reference_store_id: The references' reference store ID.
            max_results: The maximum number of references to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/references"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreReferencesRequest | ReferencestoreReferencesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReferencesResponse],
            error_mapper=list_references_error_mapper,
            request_options=request_options,
        )

    async def start_reference_import_job(
        self,
        reference_store_id: str,
        *,
        body: ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReferenceImportJobResponse, StartReferenceImportJobErrorBody]:
        """Imports a reference genome from Amazon S3 into a specified reference store. You can have multiple reference
        genomes in a reference store. You can only import reference genomes one at a time into each reference store.
        Monitor the status of your reference import job by using the GetReferenceImportJob API operation.

        Args:
            reference_store_id: The job's reference store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/referencestore/{referenceStoreId}/importjob"),
            path_params=[param[str]("referenceStoreId", reference_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReferencestoreImportjobRequest | ReferencestoreImportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartReferenceImportJobResponse],
            error_mapper=start_reference_import_job_error_mapper,
            request_options=request_options,
        )
