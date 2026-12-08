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
from ..errors.abort_multipart_read_set_upload_error import (
    AbortMultipartReadSetUploadErrorBody,
    abort_multipart_read_set_upload_error_mapper,
)
from ..errors.batch_delete_read_set_error import BatchDeleteReadSetErrorBody, batch_delete_read_set_error_mapper
from ..errors.complete_multipart_read_set_upload_error import (
    CompleteMultipartReadSetUploadErrorBody,
    complete_multipart_read_set_upload_error_mapper,
)
from ..errors.create_multipart_read_set_upload_error import (
    CreateMultipartReadSetUploadErrorBody,
    create_multipart_read_set_upload_error_mapper,
)
from ..errors.create_sequence_store_error import CreateSequenceStoreErrorBody, create_sequence_store_error_mapper
from ..errors.delete_sequence_store_error import DeleteSequenceStoreErrorBody, delete_sequence_store_error_mapper
from ..errors.get_read_set_activation_job_error import (
    GetReadSetActivationJobErrorBody,
    get_read_set_activation_job_error_mapper,
)
from ..errors.get_read_set_error import GetReadSetErrorBody, get_read_set_error_mapper
from ..errors.get_read_set_export_job_error import GetReadSetExportJobErrorBody, get_read_set_export_job_error_mapper
from ..errors.get_read_set_import_job_error import GetReadSetImportJobErrorBody, get_read_set_import_job_error_mapper
from ..errors.get_read_set_metadata_error import GetReadSetMetadataErrorBody, get_read_set_metadata_error_mapper
from ..errors.get_sequence_store_error import GetSequenceStoreErrorBody, get_sequence_store_error_mapper
from ..errors.list_multipart_read_set_uploads_error import (
    ListMultipartReadSetUploadsErrorBody,
    list_multipart_read_set_uploads_error_mapper,
)
from ..errors.list_read_set_activation_jobs_error import (
    ListReadSetActivationJobsErrorBody,
    list_read_set_activation_jobs_error_mapper,
)
from ..errors.list_read_set_export_jobs_error import (
    ListReadSetExportJobsErrorBody,
    list_read_set_export_jobs_error_mapper,
)
from ..errors.list_read_set_import_jobs_error import (
    ListReadSetImportJobsErrorBody,
    list_read_set_import_jobs_error_mapper,
)
from ..errors.list_read_set_upload_parts_error import (
    ListReadSetUploadPartsErrorBody,
    list_read_set_upload_parts_error_mapper,
)
from ..errors.list_read_sets_error import ListReadSetsErrorBody, list_read_sets_error_mapper
from ..errors.start_read_set_activation_job_error import (
    StartReadSetActivationJobErrorBody,
    start_read_set_activation_job_error_mapper,
)
from ..errors.start_read_set_export_job_error import (
    StartReadSetExportJobErrorBody,
    start_read_set_export_job_error_mapper,
)
from ..errors.start_read_set_import_job_error import (
    StartReadSetImportJobErrorBody,
    start_read_set_import_job_error_mapper,
)
from ..errors.upload_read_set_part_error import UploadReadSetPartErrorBody, upload_read_set_part_error_mapper
from ..models.batch_delete_read_set_response import BatchDeleteReadSetResponse
from ..models.complete_multipart_read_set_upload_response import CompleteMultipartReadSetUploadResponse
from ..models.create_multipart_read_set_upload_response import CreateMultipartReadSetUploadResponse
from ..models.create_sequence_store_response import CreateSequenceStoreResponse
from ..models.get_read_set_activation_job_response import GetReadSetActivationJobResponse
from ..models.get_read_set_export_job_response import GetReadSetExportJobResponse
from ..models.get_read_set_import_job_response import GetReadSetImportJobResponse
from ..models.get_read_set_metadata_response import GetReadSetMetadataResponse
from ..models.get_read_set_response import GetReadSetResponse
from ..models.get_sequence_store_response import GetSequenceStoreResponse
from ..models.list_multipart_read_set_uploads_response import ListMultipartReadSetUploadsResponse
from ..models.list_read_set_activation_jobs_response import ListReadSetActivationJobsResponse
from ..models.list_read_set_export_jobs_response import ListReadSetExportJobsResponse
from ..models.list_read_set_import_jobs_response import ListReadSetImportJobsResponse
from ..models.list_read_set_upload_parts_response import ListReadSetUploadPartsResponse
from ..models.list_read_sets_response import ListReadSetsResponse
from ..models.sequencestore_activationjob_request import (
    SequencestoreActivationjobRequest,
    SequencestoreActivationjobRequestDict,
)
from ..models.sequencestore_activationjobs_request import (
    SequencestoreActivationjobsRequest,
    SequencestoreActivationjobsRequestDict,
)
from ..models.sequencestore_exportjob_request import SequencestoreExportjobRequest, SequencestoreExportjobRequestDict
from ..models.sequencestore_exportjobs_request import SequencestoreExportjobsRequest, SequencestoreExportjobsRequestDict
from ..models.sequencestore_importjob_request import SequencestoreImportjobRequest, SequencestoreImportjobRequestDict
from ..models.sequencestore_importjobs_request import SequencestoreImportjobsRequest, SequencestoreImportjobsRequestDict
from ..models.sequencestore_readset_batch_delete_request import (
    SequencestoreReadsetBatchDeleteRequest,
    SequencestoreReadsetBatchDeleteRequestDict,
)
from ..models.sequencestore_readsets_request import SequencestoreReadsetsRequest, SequencestoreReadsetsRequestDict
from ..models.sequencestore_request import SequencestoreRequest, SequencestoreRequestDict
from ..models.sequencestore_upload_complete_request import (
    SequencestoreUploadCompleteRequest,
    SequencestoreUploadCompleteRequestDict,
)
from ..models.sequencestore_upload_parts_request import (
    SequencestoreUploadPartsRequest,
    SequencestoreUploadPartsRequestDict,
)
from ..models.sequencestore_upload_request import SequencestoreUploadRequest, SequencestoreUploadRequestDict
from ..models.start_read_set_activation_job_response import StartReadSetActivationJobResponse
from ..models.start_read_set_export_job_response import StartReadSetExportJobResponse
from ..models.start_read_set_import_job_response import StartReadSetImportJobResponse
from ..models.upload_read_set_part_response import UploadReadSetPartResponse
from ..server.server import Server


class Sequencestore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SequencestoreWithRawResponse(client, server, auth)

    def abort_multipart_read_set_upload(
        self, sequence_store_id: str, upload_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a multipart read set upload into a sequence store and returns a response with no body if the operation
        is successful. To confirm that a multipart read set upload has been stopped, use the ListMultipartReadSetUploads
        API operation to view all active multipart read set uploads.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.abort_multipart_read_set_upload(
                sequence_store_id, upload_id, request_options=request_options
            ),
        )

    def batch_delete_read_set(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteReadSetResponse:
        """Deletes one or more read sets. If the operation is successful, it returns a response with no body. If there
        is an error with deleting one of the read sets, the operation returns an error list. If the operation
        successfully deletes only a subset of files, it will return an error list for the remaining files that fail to
        be deleted. There is a limit of 100 read sets that can be deleted in each BatchDeleteReadSet API call.

        Args:
            sequence_store_id: The read sets' sequence store ID.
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
            self._with_raw_response.batch_delete_read_set(sequence_store_id, body=body, request_options=request_options)
        )

    def complete_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CompleteMultipartReadSetUploadResponse:
        """Completes a multipart read set upload into a sequence store after you have initiated the upload process with
        CreateMultipartReadSetUpload and uploaded all read set parts using UploadReadSetPart. You must specify the parts
        you uploaded using the parts parameter. If the operation is successful, it returns the read set ID(s) of the
        uploaded read set(s). For more information, see Direct upload to a sequence store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.complete_multipart_read_set_upload(
                sequence_store_id, upload_id, body=body, request_options=request_options
            ),
        )

    def create_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMultipartReadSetUploadResponse:
        """Initiates a multipart read set upload for uploading partitioned source files into a sequence store. You can
        directly import source files from an EC2 instance and other local compute, or from an S3 bucket. To separate
        these source files into parts, use the split operation. Each part cannot be larger than 100 MB. If the operation
        is successful, it provides an uploadId which is required by the UploadReadSetPart API operation to upload parts
        into a sequence store. To continue uploading a multipart read set into your sequence store, you must use the
        UploadReadSetPart API operation to upload each part individually following the steps below: Specify the uploadId
        obtained from the previous call to CreateMultipartReadSetUpload. Upload parts for that uploadId. When you have
        finished uploading parts, use the CompleteMultipartReadSetUpload API to complete the multipart read set upload
        and to retrieve the final read set IDs in the response. To learn more about creating parts and the split
        operation, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store that is the destination of the multipart uploads.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_multipart_read_set_upload(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    def create_sequence_store(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSequenceStoreResponse:
        """Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files
        called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a
        sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is
        not required. You can create multiple sequence stores per region per account. The following are optional
        parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3
        access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to
        define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup
        location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that
        propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the
        Amazon Web Services HealthOmics User Guide.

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
        return unwrap(self._with_raw_response.create_sequence_store(body=body, request_options=request_options))

    def delete_sequence_store(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a sequence store and returns a response with no body if the operation is successful. You can only
        delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to
        ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags
        associated with the store are also deleted. For more information, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The sequence store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_sequence_store(id_, request_options=request_options))

    def get_read_set(
        self,
        id_: str,
        sequence_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetReadSetResponse:
        """Retrieves detailed information from parts of a read set and returns the read set in the same format that it
        was uploaded. You must have read sets uploaded to your sequence store in order to run this operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RangeNotSatisfiableException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RequestTimeoutException |
                ConflictException | RangeNotSatisfiableException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_read_set(
                id_, sequence_store_id, part_number, file=file, request_options=request_options
            ),
        )

    def get_read_set_activation_job(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReadSetActivationJobResponse:
        """Returns detailed information about the status of a read set activation job in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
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
            self._with_raw_response.get_read_set_activation_job(id_, sequence_store_id, request_options=request_options)
        )

    def get_read_set_export_job(
        self, sequence_store_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReadSetExportJobResponse:
        """Retrieves status information about a read set export job and returns the data in JSON format. Use this
        operation to actively monitor the progress of an export job.

        Args:
            sequence_store_id: The job's sequence store ID.
            id_: The job's ID.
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
            self._with_raw_response.get_read_set_export_job(sequence_store_id, id_, request_options=request_options)
        )

    def get_read_set_import_job(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReadSetImportJobResponse:
        """Gets detailed and status information about a read set import job and returns the data in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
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
            self._with_raw_response.get_read_set_import_job(id_, sequence_store_id, request_options=request_options)
        )

    def get_read_set_metadata(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReadSetMetadataResponse:
        """Retrieves the metadata for a read set from a sequence store in JSON format. This operation does not return
        tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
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
            self._with_raw_response.get_read_set_metadata(id_, sequence_store_id, request_options=request_options)
        )

    def get_sequence_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSequenceStoreResponse:
        """Retrieves metadata for a sequence store using its ID and returns it in JSON format.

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
        return unwrap(self._with_raw_response.get_sequence_store(id_, request_options=request_options))

    def list_multipart_read_set_uploads(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMultipartReadSetUploadsResponse:
        """Lists in-progress multipart read set uploads for a sequence store and returns it in a JSON formatted output.
        Multipart read set uploads are initiated by the CreateMultipartReadSetUploads API operation. This operation
        returns a response with no body when the upload is complete.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            max_results: The maximum number of multipart uploads returned in a page.
            next_token: Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_multipart_read_set_uploads(
                sequence_store_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_read_set_activation_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReadSetActivationJobsResponse:
        """Retrieves a list of read set activation jobs and returns the metadata in a JSON formatted output. To extract
        metadata from a read set activation job, use the GetReadSetActivationJob API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            max_results: The maximum number of read set activation jobs to return in one page of results.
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
            self._with_raw_response.list_read_set_activation_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_read_set_export_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReadSetExportJobsResponse:
        """Retrieves a list of read set export jobs in a JSON formatted response. This API operation is used to check
        the status of a read set export job initiated by the StartReadSetExportJob API operation.

        Args:
            sequence_store_id: The jobs' sequence store ID.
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
            self._with_raw_response.list_read_set_export_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_read_set_import_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReadSetImportJobsResponse:
        """Retrieves a list of read set import jobs and returns the data in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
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
            self._with_raw_response.list_read_set_import_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_read_set_upload_parts(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReadSetUploadPartsResponse:
        """Lists all parts in a multipart read set upload for a sequence store and returns the metadata in a JSON
        formatted output.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            upload_id: The ID for the initiated multipart upload.
            max_results: The maximum number of read set upload parts returned in a page.
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_read_set_upload_parts(
                sequence_store_id,
                upload_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def list_read_sets(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReadSetsResponse:
        """Retrieves a list of read sets from a sequence store ID and returns the metadata in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of read sets to return in one page of results.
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
            self._with_raw_response.list_read_sets(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    def start_read_set_activation_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartReadSetActivationJobResponse:
        """Activates an archived read set and returns its metadata in a JSON formatted output. Amazon Web Services
        HealthOmics automatically archives unused read sets after 30 days. To monitor the status of your read set
        activation job, use the GetReadSetActivationJob operation. To learn more, see Activating read sets in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            self._with_raw_response.start_read_set_activation_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    def start_read_set_export_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartReadSetExportJobResponse:
        """Starts a read set export job. When the export job is finished, the read set is exported to an Amazon S3
        bucket which can be retrieved using the GetReadSetExportJob API operation. To monitor the status of the export
        job, use the ListReadSetExportJobs API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            self._with_raw_response.start_read_set_export_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    def start_read_set_import_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartReadSetImportJobResponse:
        """Imports a read set from the sequence store. Read set import jobs support a maximum of 100 read sets of
        different types. Monitor the progress of your read set import job by calling the GetReadSetImportJob API
        operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            self._with_raw_response.start_read_set_import_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    def upload_read_set_part(
        self,
        sequence_store_id: str,
        upload_id: str,
        part_source: str,
        part_number: int,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UploadReadSetPartResponse:
        """Uploads a specific part of a read set into a sequence store. When you a upload a read set part with a part
        number that already exists, the new part replaces the existing one. This operation returns a JSON formatted
        response containing a string identifier that is used to confirm that parts are being added to the intended
        upload. For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart upload.
            upload_id: The ID for the initiated multipart upload.
            part_source: The source file for an upload part.
            part_number: The number of the part being uploaded.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.upload_read_set_part(
                sequence_store_id, upload_id, part_source, part_number, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SequencestoreWithRawResponse:
        return self._with_raw_response


class AsyncSequencestore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSequencestoreWithRawResponse(client, server, auth)

    async def abort_multipart_read_set_upload(
        self, sequence_store_id: str, upload_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a multipart read set upload into a sequence store and returns a response with no body if the operation
        is successful. To confirm that a multipart read set upload has been stopped, use the ListMultipartReadSetUploads
        API operation to view all active multipart read set uploads.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.abort_multipart_read_set_upload(
                sequence_store_id, upload_id, request_options=request_options
            ),
        )

    async def batch_delete_read_set(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteReadSetResponse:
        """Deletes one or more read sets. If the operation is successful, it returns a response with no body. If there
        is an error with deleting one of the read sets, the operation returns an error list. If the operation
        successfully deletes only a subset of files, it will return an error list for the remaining files that fail to
        be deleted. There is a limit of 100 read sets that can be deleted in each BatchDeleteReadSet API call.

        Args:
            sequence_store_id: The read sets' sequence store ID.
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
            await self._with_raw_response.batch_delete_read_set(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    async def complete_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CompleteMultipartReadSetUploadResponse:
        """Completes a multipart read set upload into a sequence store after you have initiated the upload process with
        CreateMultipartReadSetUpload and uploaded all read set parts using UploadReadSetPart. You must specify the parts
        you uploaded using the parts parameter. If the operation is successful, it returns the read set ID(s) of the
        uploaded read set(s). For more information, see Direct upload to a sequence store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.complete_multipart_read_set_upload(
                sequence_store_id, upload_id, body=body, request_options=request_options
            ),
        )

    async def create_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMultipartReadSetUploadResponse:
        """Initiates a multipart read set upload for uploading partitioned source files into a sequence store. You can
        directly import source files from an EC2 instance and other local compute, or from an S3 bucket. To separate
        these source files into parts, use the split operation. Each part cannot be larger than 100 MB. If the operation
        is successful, it provides an uploadId which is required by the UploadReadSetPart API operation to upload parts
        into a sequence store. To continue uploading a multipart read set into your sequence store, you must use the
        UploadReadSetPart API operation to upload each part individually following the steps below: Specify the uploadId
        obtained from the previous call to CreateMultipartReadSetUpload. Upload parts for that uploadId. When you have
        finished uploading parts, use the CompleteMultipartReadSetUpload API to complete the multipart read set upload
        and to retrieve the final read set IDs in the response. To learn more about creating parts and the split
        operation, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store that is the destination of the multipart uploads.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_multipart_read_set_upload(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    async def create_sequence_store(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSequenceStoreResponse:
        """Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files
        called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a
        sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is
        not required. You can create multiple sequence stores per region per account. The following are optional
        parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3
        access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to
        define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup
        location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that
        propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the
        Amazon Web Services HealthOmics User Guide.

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
        return unwrap(await self._with_raw_response.create_sequence_store(body=body, request_options=request_options))

    async def delete_sequence_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a sequence store and returns a response with no body if the operation is successful. You can only
        delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to
        ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags
        associated with the store are also deleted. For more information, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The sequence store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_sequence_store(id_, request_options=request_options))

    async def get_read_set(
        self,
        id_: str,
        sequence_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetReadSetResponse:
        """Retrieves detailed information from parts of a read set and returns the read set in the same format that it
        was uploaded. You must have read sets uploaded to your sequence store in order to run this operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RangeNotSatisfiableException
                RequestTimeoutException ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RequestTimeoutException |
                ConflictException | RangeNotSatisfiableException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_read_set(
                id_, sequence_store_id, part_number, file=file, request_options=request_options
            ),
        )

    async def get_read_set_activation_job(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReadSetActivationJobResponse:
        """Returns detailed information about the status of a read set activation job in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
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
            await self._with_raw_response.get_read_set_activation_job(
                id_, sequence_store_id, request_options=request_options
            ),
        )

    async def get_read_set_export_job(
        self, sequence_store_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReadSetExportJobResponse:
        """Retrieves status information about a read set export job and returns the data in JSON format. Use this
        operation to actively monitor the progress of an export job.

        Args:
            sequence_store_id: The job's sequence store ID.
            id_: The job's ID.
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
            await self._with_raw_response.get_read_set_export_job(
                sequence_store_id, id_, request_options=request_options
            ),
        )

    async def get_read_set_import_job(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReadSetImportJobResponse:
        """Gets detailed and status information about a read set import job and returns the data in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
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
            await self._with_raw_response.get_read_set_import_job(
                id_, sequence_store_id, request_options=request_options
            ),
        )

    async def get_read_set_metadata(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReadSetMetadataResponse:
        """Retrieves the metadata for a read set from a sequence store in JSON format. This operation does not return
        tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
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
            await self._with_raw_response.get_read_set_metadata(id_, sequence_store_id, request_options=request_options)
        )

    async def get_sequence_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSequenceStoreResponse:
        """Retrieves metadata for a sequence store using its ID and returns it in JSON format.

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
        return unwrap(await self._with_raw_response.get_sequence_store(id_, request_options=request_options))

    async def list_multipart_read_set_uploads(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMultipartReadSetUploadsResponse:
        """Lists in-progress multipart read set uploads for a sequence store and returns it in a JSON formatted output.
        Multipart read set uploads are initiated by the CreateMultipartReadSetUploads API operation. This operation
        returns a response with no body when the upload is complete.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            max_results: The maximum number of multipart uploads returned in a page.
            next_token: Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_multipart_read_set_uploads(
                sequence_store_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_read_set_activation_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReadSetActivationJobsResponse:
        """Retrieves a list of read set activation jobs and returns the metadata in a JSON formatted output. To extract
        metadata from a read set activation job, use the GetReadSetActivationJob API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            max_results: The maximum number of read set activation jobs to return in one page of results.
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
            await self._with_raw_response.list_read_set_activation_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_read_set_export_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReadSetExportJobsResponse:
        """Retrieves a list of read set export jobs in a JSON formatted response. This API operation is used to check
        the status of a read set export job initiated by the StartReadSetExportJob API operation.

        Args:
            sequence_store_id: The jobs' sequence store ID.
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
            await self._with_raw_response.list_read_set_export_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_read_set_import_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReadSetImportJobsResponse:
        """Retrieves a list of read set import jobs and returns the data in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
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
            await self._with_raw_response.list_read_set_import_jobs(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_read_set_upload_parts(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReadSetUploadPartsResponse:
        """Lists all parts in a multipart read set upload for a sequence store and returns the metadata in a JSON
        formatted output.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            upload_id: The ID for the initiated multipart upload.
            max_results: The maximum number of read set upload parts returned in a page.
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_read_set_upload_parts(
                sequence_store_id,
                upload_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_read_sets(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReadSetsResponse:
        """Retrieves a list of read sets from a sequence store ID and returns the metadata in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of read sets to return in one page of results.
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
            await self._with_raw_response.list_read_sets(
                sequence_store_id,
                max_results=max_results,
                next_token=next_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def start_read_set_activation_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartReadSetActivationJobResponse:
        """Activates an archived read set and returns its metadata in a JSON formatted output. Amazon Web Services
        HealthOmics automatically archives unused read sets after 30 days. To monitor the status of your read set
        activation job, use the GetReadSetActivationJob operation. To learn more, see Activating read sets in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            await self._with_raw_response.start_read_set_activation_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    async def start_read_set_export_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartReadSetExportJobResponse:
        """Starts a read set export job. When the export job is finished, the read set is exported to an Amazon S3
        bucket which can be retrieved using the GetReadSetExportJob API operation. To monitor the status of the export
        job, use the ListReadSetExportJobs API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            await self._with_raw_response.start_read_set_export_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    async def start_read_set_import_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartReadSetImportJobResponse:
        """Imports a read set from the sequence store. Read set import jobs support a maximum of 100 read sets of
        different types. Monitor the progress of your read set import job by calling the GetReadSetImportJob API
        operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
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
            await self._with_raw_response.start_read_set_import_job(
                sequence_store_id, body=body, request_options=request_options
            ),
        )

    async def upload_read_set_part(
        self,
        sequence_store_id: str,
        upload_id: str,
        part_source: str,
        part_number: int,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UploadReadSetPartResponse:
        """Uploads a specific part of a read set into a sequence store. When you a upload a read set part with a part
        number that already exists, the new part replaces the existing one. This operation returns a JSON formatted
        response containing a string identifier that is used to confirm that parts are being added to the intended
        upload. For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart upload.
            upload_id: The ID for the initiated multipart upload.
            part_source: The source file for an upload part.
            part_number: The number of the part being uploaded.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException NotSupportedOperationException
                RequestTimeoutException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | NotSupportedOperationException |
                RequestTimeoutException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.upload_read_set_part(
                sequence_store_id, upload_id, part_source, part_number, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSequencestoreWithRawResponse:
        return self._with_raw_response


class SequencestoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def abort_multipart_read_set_upload(
        self, sequence_store_id: str, upload_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], AbortMultipartReadSetUploadErrorBody]:
        """Stops a multipart read set upload into a sequence store and returns a response with no body if the operation
        is successful. To confirm that a multipart read set upload has been stopped, use the ListMultipartReadSetUploads
        API operation to view all active multipart read set uploads.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/abort"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=abort_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    def batch_delete_read_set(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteReadSetResponse, BatchDeleteReadSetErrorBody]:
        """Deletes one or more read sets. If the operation is successful, it returns a response with no body. If there
        is an error with deleting one of the read sets, the operation returns an error list. If the operation
        successfully deletes only a subset of files, it will return an error list for the remaining files that fail to
        be deleted. There is a limit of 100 read sets that can be deleted in each BatchDeleteReadSet API call.

        Args:
            sequence_store_id: The read sets' sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/batch/delete"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteReadSetResponse],
            error_mapper=batch_delete_read_set_error_mapper,
            request_options=request_options,
        )

    def complete_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CompleteMultipartReadSetUploadResponse, CompleteMultipartReadSetUploadErrorBody]:
        """Completes a multipart read set upload into a sequence store after you have initiated the upload process with
        CreateMultipartReadSetUpload and uploaded all read set parts using UploadReadSetPart. You must specify the parts
        you uploaded using the parts parameter. If the operation is successful, it returns the read set ID(s) of the
        uploaded read set(s). For more information, see Direct upload to a sequence store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/complete"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CompleteMultipartReadSetUploadResponse],
            error_mapper=complete_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    def create_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMultipartReadSetUploadResponse, CreateMultipartReadSetUploadErrorBody]:
        """Initiates a multipart read set upload for uploading partitioned source files into a sequence store. You can
        directly import source files from an EC2 instance and other local compute, or from an S3 bucket. To separate
        these source files into parts, use the split operation. Each part cannot be larger than 100 MB. If the operation
        is successful, it provides an uploadId which is required by the UploadReadSetPart API operation to upload parts
        into a sequence store. To continue uploading a multipart read set into your sequence store, you must use the
        UploadReadSetPart API operation to upload each part individually following the steps below: Specify the uploadId
        obtained from the previous call to CreateMultipartReadSetUpload. Upload parts for that uploadId. When you have
        finished uploading parts, use the CompleteMultipartReadSetUpload API to complete the multipart read set upload
        and to retrieve the final read set IDs in the response. To learn more about creating parts and the split
        operation, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store that is the destination of the multipart uploads.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadRequest | SequencestoreUploadRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMultipartReadSetUploadResponse],
            error_mapper=create_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    def create_sequence_store(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStoreErrorBody]:
        """Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files
        called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a
        sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is
        not required. You can create multiple sequence stores per region per account. The following are optional
        parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3
        access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to
        define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup
        location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that
        propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreRequest | SequencestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSequenceStoreResponse],
            error_mapper=create_sequence_store_error_mapper,
            request_options=request_options,
        )

    def delete_sequence_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSequenceStoreErrorBody]:
        """Deletes a sequence store and returns a response with no body if the operation is successful. You can only
        delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to
        ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags
        associated with the store are also deleted. For more information, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The sequence store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_sequence_store_error_mapper,
            request_options=request_options,
        )

    def get_read_set(
        self,
        id_: str,
        sequence_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetReadSetResponse, GetReadSetErrorBody]:
        """Retrieves detailed information from parts of a read set and returns the read set in the same format that it
        was uploaded. You must have read sets uploaded to your sequence store in order to run this operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int]("partNumber", part_number), param[str | None]("file", file)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReadSetResponse],
            error_mapper=get_read_set_error_mapper,
            request_options=request_options,
        )

    def get_read_set_activation_job(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetActivationJobResponse, GetReadSetActivationJobErrorBody]:
        """Returns detailed information about the status of a read set activation job in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReadSetActivationJobResponse],
            error_mapper=get_read_set_activation_job_error_mapper,
            request_options=request_options,
        )

    def get_read_set_export_job(
        self, sequence_store_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetExportJobResponse, GetReadSetExportJobErrorBody]:
        """Retrieves status information about a read set export job and returns the data in JSON format. Use this
        operation to actively monitor the progress of an export job.

        Args:
            sequence_store_id: The job's sequence store ID.
            id_: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjob/{id}"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReadSetExportJobResponse],
            error_mapper=get_read_set_export_job_error_mapper,
            request_options=request_options,
        )

    def get_read_set_import_job(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetImportJobResponse, GetReadSetImportJobErrorBody]:
        """Gets detailed and status information about a read set import job and returns the data in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReadSetImportJobResponse],
            error_mapper=get_read_set_import_job_error_mapper,
            request_options=request_options,
        )

    def get_read_set_metadata(
        self, id_: str, sequence_store_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetMetadataResponse, GetReadSetMetadataErrorBody]:
        """Retrieves the metadata for a read set from a sequence store in JSON format. This operation does not return
        tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/{id}/metadata"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReadSetMetadataResponse],
            error_mapper=get_read_set_metadata_error_mapper,
            request_options=request_options,
        )

    def get_sequence_store(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSequenceStoreResponse, GetSequenceStoreErrorBody]:
        """Retrieves metadata for a sequence store using its ID and returns it in JSON format.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSequenceStoreResponse],
            error_mapper=get_sequence_store_error_mapper,
            request_options=request_options,
        )

    def list_multipart_read_set_uploads(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMultipartReadSetUploadsResponse, ListMultipartReadSetUploadsErrorBody]:
        """Lists in-progress multipart read set uploads for a sequence store and returns it in a JSON formatted output.
        Multipart read set uploads are initiated by the CreateMultipartReadSetUploads API operation. This operation
        returns a response with no body when the upload is complete.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            max_results: The maximum number of multipart uploads returned in a page.
            next_token: Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/uploads"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMultipartReadSetUploadsResponse],
            error_mapper=list_multipart_read_set_uploads_error_mapper,
            request_options=request_options,
        )

    def list_read_set_activation_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetActivationJobsResponse, ListReadSetActivationJobsErrorBody]:
        """Retrieves a list of read set activation jobs and returns the metadata in a JSON formatted output. To extract
        metadata from a read set activation job, use the GetReadSetActivationJob API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            max_results: The maximum number of read set activation jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReadSetActivationJobsResponse],
            error_mapper=list_read_set_activation_jobs_error_mapper,
            request_options=request_options,
        )

    def list_read_set_export_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetExportJobsResponse, ListReadSetExportJobsErrorBody]:
        """Retrieves a list of read set export jobs in a JSON formatted response. This API operation is used to check
        the status of a read set export job initiated by the StartReadSetExportJob API operation.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReadSetExportJobsResponse],
            error_mapper=list_read_set_export_jobs_error_mapper,
            request_options=request_options,
        )

    def list_read_set_import_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetImportJobsResponse, ListReadSetImportJobsErrorBody]:
        """Retrieves a list of read set import jobs and returns the data in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReadSetImportJobsResponse],
            error_mapper=list_read_set_import_jobs_error_mapper,
            request_options=request_options,
        )

    def list_read_set_upload_parts(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetUploadPartsResponse, ListReadSetUploadPartsErrorBody]:
        """Lists all parts in a multipart read set upload for a sequence store and returns the metadata in a JSON
        formatted output.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            upload_id: The ID for the initiated multipart upload.
            max_results: The maximum number of read set upload parts returned in a page.
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/parts"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReadSetUploadPartsResponse],
            error_mapper=list_read_set_upload_parts_error_mapper,
            request_options=request_options,
        )

    def list_read_sets(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetsResponse, ListReadSetsErrorBody]:
        """Retrieves a list of read sets from a sequence store ID and returns the metadata in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of read sets to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readsets"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReadSetsResponse],
            error_mapper=list_read_sets_error_mapper,
            request_options=request_options,
        )

    def start_read_set_activation_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetActivationJobResponse, StartReadSetActivationJobErrorBody]:
        """Activates an archived read set and returns its metadata in a JSON formatted output. Amazon Web Services
        HealthOmics automatically archives unused read sets after 30 days. To monitor the status of your read set
        activation job, use the GetReadSetActivationJob operation. To learn more, see Activating read sets in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartReadSetActivationJobResponse],
            error_mapper=start_read_set_activation_job_error_mapper,
            request_options=request_options,
        )

    def start_read_set_export_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetExportJobResponse, StartReadSetExportJobErrorBody]:
        """Starts a read set export job. When the export job is finished, the read set is exported to an Amazon S3
        bucket which can be retrieved using the GetReadSetExportJob API operation. To monitor the status of the export
        job, use the ListReadSetExportJobs API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartReadSetExportJobResponse],
            error_mapper=start_read_set_export_job_error_mapper,
            request_options=request_options,
        )

    def start_read_set_import_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetImportJobResponse, StartReadSetImportJobErrorBody]:
        """Imports a read set from the sequence store. Read set import jobs support a maximum of 100 read sets of
        different types. Monitor the progress of your read set import job by calling the GetReadSetImportJob API
        operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartReadSetImportJobResponse],
            error_mapper=start_read_set_import_job_error_mapper,
            request_options=request_options,
        )

    def upload_read_set_part(
        self,
        sequence_store_id: str,
        upload_id: str,
        part_source: str,
        part_number: int,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UploadReadSetPartResponse, UploadReadSetPartErrorBody]:
        """Uploads a specific part of a read set into a sequence store. When you a upload a read set part with a part
        number that already exists, the new part replaces the existing one. This operation returns a JSON formatted
        response containing a string identifier that is used to confirm that parts are being added to the intended
        upload. For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart upload.
            upload_id: The ID for the initiated multipart upload.
            part_source: The source file for an upload part.
            part_number: The number of the part being uploaded.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/part"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            query_params=[param[str]("partSource", part_source), param[int]("partNumber", part_number)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UploadReadSetPartResponse],
            error_mapper=upload_read_set_part_error_mapper,
            request_options=request_options,
        )


class AsyncSequencestoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def abort_multipart_read_set_upload(
        self, sequence_store_id: str, upload_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], AbortMultipartReadSetUploadErrorBody]:
        """Stops a multipart read set upload into a sequence store and returns a response with no body if the operation
        is successful. To confirm that a multipart read set upload has been stopped, use the ListMultipartReadSetUploads
        API operation to view all active multipart read set uploads.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/abort"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=abort_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_read_set(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteReadSetResponse, BatchDeleteReadSetErrorBody]:
        """Deletes one or more read sets. If the operation is successful, it returns a response with no body. If there
        is an error with deleting one of the read sets, the operation returns an error list. If the operation
        successfully deletes only a subset of files, it will return an error list for the remaining files that fail to
        be deleted. There is a limit of 100 read sets that can be deleted in each BatchDeleteReadSet API call.

        Args:
            sequence_store_id: The read sets' sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/batch/delete"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreReadsetBatchDeleteRequest | SequencestoreReadsetBatchDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteReadSetResponse],
            error_mapper=batch_delete_read_set_error_mapper,
            request_options=request_options,
        )

    async def complete_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        body: SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CompleteMultipartReadSetUploadResponse, CompleteMultipartReadSetUploadErrorBody]:
        """Completes a multipart read set upload into a sequence store after you have initiated the upload process with
        CreateMultipartReadSetUpload and uploaded all read set parts using UploadReadSetPart. You must specify the parts
        you uploaded using the parts parameter. If the operation is successful, it returns the read set ID(s) of the
        uploaded read set(s). For more information, see Direct upload to a sequence store in the Amazon Web Services
        HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store involved in the multipart upload.
            upload_id: The ID for the multipart upload.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/complete"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadCompleteRequest | SequencestoreUploadCompleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CompleteMultipartReadSetUploadResponse],
            error_mapper=complete_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    async def create_multipart_read_set_upload(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreUploadRequest | SequencestoreUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMultipartReadSetUploadResponse, CreateMultipartReadSetUploadErrorBody]:
        """Initiates a multipart read set upload for uploading partitioned source files into a sequence store. You can
        directly import source files from an EC2 instance and other local compute, or from an S3 bucket. To separate
        these source files into parts, use the split operation. Each part cannot be larger than 100 MB. If the operation
        is successful, it provides an uploadId which is required by the UploadReadSetPart API operation to upload parts
        into a sequence store. To continue uploading a multipart read set into your sequence store, you must use the
        UploadReadSetPart API operation to upload each part individually following the steps below: Specify the uploadId
        obtained from the previous call to CreateMultipartReadSetUpload. Upload parts for that uploadId. When you have
        finished uploading parts, use the CompleteMultipartReadSetUpload API to complete the multipart read set upload
        and to retrieve the final read set IDs in the response. To learn more about creating parts and the split
        operation, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The sequence store ID for the store that is the destination of the multipart uploads.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadRequest | SequencestoreUploadRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMultipartReadSetUploadResponse],
            error_mapper=create_multipart_read_set_upload_error_mapper,
            request_options=request_options,
        )

    async def create_sequence_store(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStoreErrorBody]:
        """Creates a sequence store and returns its metadata. Sequence stores are used to store sequence data files
        called read sets that are saved in FASTQ, BAM, uBAM, or CRAM formats. For aligned formats (BAM and CRAM), a
        sequence store can only use one reference genome. For unaligned formats (FASTQ and uBAM), a reference genome is
        not required. You can create multiple sequence stores per region per account. The following are optional
        parameters you can specify for your sequence store: Use s3AccessConfig to configure your sequence store with S3
        access logs (recommended). Use sseConfig to define your own KMS key for encryption. Use eTagAlgorithmFamily to
        define which algorithm to use for the HealthOmics eTag on objects. Use fallbackLocation to define a backup
        location for storing files that have failed a direct upload. Use propagatedSetLevelTags to configure tags that
        propagate to all objects in your store. For more information, see Creating a HealthOmics sequence store in the
        Amazon Web Services HealthOmics User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreRequest | SequencestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSequenceStoreResponse],
            error_mapper=create_sequence_store_error_mapper,
            request_options=request_options,
        )

    async def delete_sequence_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSequenceStoreErrorBody]:
        """Deletes a sequence store and returns a response with no body if the operation is successful. You can only
        delete a sequence store when it does not contain any read sets. Use the BatchDeleteReadSet API operation to
        ensure that all read sets in the sequence store are deleted. When a sequence store is deleted, all tags
        associated with the store are also deleted. For more information, see Deleting HealthOmics reference and
        sequence stores in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The sequence store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_sequence_store_error_mapper,
            request_options=request_options,
        )

    async def get_read_set(
        self,
        id_: str,
        sequence_store_id: str,
        part_number: int,
        *,
        file: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetReadSetResponse, GetReadSetErrorBody]:
        """Retrieves detailed information from parts of a read set and returns the read set in the same format that it
        was uploaded. You must have read sets uploaded to your sequence store in order to run this operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            part_number: The part number to retrieve.
            file: The file to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int]("partNumber", part_number), param[str | None]("file", file)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReadSetResponse],
            error_mapper=get_read_set_error_mapper,
            request_options=request_options,
        )

    async def get_read_set_activation_job(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetActivationJobResponse, GetReadSetActivationJobErrorBody]:
        """Returns detailed information about the status of a read set activation job in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReadSetActivationJobResponse],
            error_mapper=get_read_set_activation_job_error_mapper,
            request_options=request_options,
        )

    async def get_read_set_export_job(
        self, sequence_store_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetExportJobResponse, GetReadSetExportJobErrorBody]:
        """Retrieves status information about a read set export job and returns the data in JSON format. Use this
        operation to actively monitor the progress of an export job.

        Args:
            sequence_store_id: The job's sequence store ID.
            id_: The job's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjob/{id}"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReadSetExportJobResponse],
            error_mapper=get_read_set_export_job_error_mapper,
            request_options=request_options,
        )

    async def get_read_set_import_job(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetImportJobResponse, GetReadSetImportJobErrorBody]:
        """Gets detailed and status information about a read set import job and returns the data in JSON format.

        Args:
            id_: The job's ID.
            sequence_store_id: The job's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjob/{id}"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReadSetImportJobResponse],
            error_mapper=get_read_set_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_read_set_metadata(
        self, id_: str, sequence_store_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReadSetMetadataResponse, GetReadSetMetadataErrorBody]:
        """Retrieves the metadata for a read set from a sequence store in JSON format. This operation does not return
        tags. To retrieve the list of tags for a read set, use the ListTagsForResource API operation.

        Args:
            id_: The read set's ID.
            sequence_store_id: The read set's sequence store ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readset/{id}/metadata"),
            path_params=[param[str]("id", id_), param[str]("sequenceStoreId", sequence_store_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReadSetMetadataResponse],
            error_mapper=get_read_set_metadata_error_mapper,
            request_options=request_options,
        )

    async def get_sequence_store(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSequenceStoreResponse, GetSequenceStoreErrorBody]:
        """Retrieves metadata for a sequence store using its ID and returns it in JSON format.

        Args:
            id_: The store's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSequenceStoreResponse],
            error_mapper=get_sequence_store_error_mapper,
            request_options=request_options,
        )

    async def list_multipart_read_set_uploads(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMultipartReadSetUploadsResponse, ListMultipartReadSetUploadsErrorBody]:
        """Lists in-progress multipart read set uploads for a sequence store and returns it in a JSON formatted output.
        Multipart read set uploads are initiated by the CreateMultipartReadSetUploads API operation. This operation
        returns a response with no body when the upload is complete.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            max_results: The maximum number of multipart uploads returned in a page.
            next_token: Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get
                the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/uploads"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMultipartReadSetUploadsResponse],
            error_mapper=list_multipart_read_set_uploads_error_mapper,
            request_options=request_options,
        )

    async def list_read_set_activation_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetActivationJobsResponse, ListReadSetActivationJobsErrorBody]:
        """Retrieves a list of read set activation jobs and returns the metadata in a JSON formatted output. To extract
        metadata from a read set activation job, use the GetReadSetActivationJob API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            max_results: The maximum number of read set activation jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreActivationjobsRequest | SequencestoreActivationjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReadSetActivationJobsResponse],
            error_mapper=list_read_set_activation_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_read_set_export_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetExportJobsResponse, ListReadSetExportJobsErrorBody]:
        """Retrieves a list of read set export jobs in a JSON formatted response. This API operation is used to check
        the status of a read set export job initiated by the StartReadSetExportJob API operation.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreExportjobsRequest | SequencestoreExportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReadSetExportJobsResponse],
            error_mapper=list_read_set_export_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_read_set_import_jobs(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetImportJobsResponse, ListReadSetImportJobsErrorBody]:
        """Retrieves a list of read set import jobs and returns the data in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of jobs to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjobs"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreImportjobsRequest | SequencestoreImportjobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReadSetImportJobsResponse],
            error_mapper=list_read_set_import_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_read_set_upload_parts(
        self,
        sequence_store_id: str,
        upload_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetUploadPartsResponse, ListReadSetUploadPartsErrorBody]:
        """Lists all parts in a multipart read set upload for a sequence store and returns the metadata in a JSON
        formatted output.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart uploads.
            upload_id: The ID for the initiated multipart upload.
            max_results: The maximum number of read set upload parts returned in a page.
            next_token: Next token returned in the response of a previous ListReadSetUploadPartsRequest call. Used to
                get the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/parts"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreUploadPartsRequest | SequencestoreUploadPartsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReadSetUploadPartsResponse],
            error_mapper=list_read_set_upload_parts_error_mapper,
            request_options=request_options,
        )

    async def list_read_sets(
        self,
        sequence_store_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReadSetsResponse, ListReadSetsErrorBody]:
        """Retrieves a list of read sets from a sequence store ID and returns the metadata in JSON format.

        Args:
            sequence_store_id: The jobs' sequence store ID.
            max_results: The maximum number of read sets to return in one page of results.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/readsets"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreReadsetsRequest | SequencestoreReadsetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReadSetsResponse],
            error_mapper=list_read_sets_error_mapper,
            request_options=request_options,
        )

    async def start_read_set_activation_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetActivationJobResponse, StartReadSetActivationJobErrorBody]:
        """Activates an archived read set and returns its metadata in a JSON formatted output. Amazon Web Services
        HealthOmics automatically archives unused read sets after 30 days. To monitor the status of your read set
        activation job, use the GetReadSetActivationJob operation. To learn more, see Activating read sets in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/activationjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreActivationjobRequest | SequencestoreActivationjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartReadSetActivationJobResponse],
            error_mapper=start_read_set_activation_job_error_mapper,
            request_options=request_options,
        )

    async def start_read_set_export_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetExportJobResponse, StartReadSetExportJobErrorBody]:
        """Starts a read set export job. When the export job is finished, the read set is exported to an Amazon S3
        bucket which can be retrieved using the GetReadSetExportJob API operation. To monitor the status of the export
        job, use the ListReadSetExportJobs API operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/exportjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreExportjobRequest | SequencestoreExportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartReadSetExportJobResponse],
            error_mapper=start_read_set_export_job_error_mapper,
            request_options=request_options,
        )

    async def start_read_set_import_job(
        self,
        sequence_store_id: str,
        *,
        body: SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartReadSetImportJobResponse, StartReadSetImportJobErrorBody]:
        """Imports a read set from the sequence store. Read set import jobs support a maximum of 100 read sets of
        different types. Monitor the progress of your read set import job by calling the GetReadSetImportJob API
        operation.

        Args:
            sequence_store_id: The read set's sequence store ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/importjob"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoreImportjobRequest | SequencestoreImportjobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartReadSetImportJobResponse],
            error_mapper=start_read_set_import_job_error_mapper,
            request_options=request_options,
        )

    async def upload_read_set_part(
        self,
        sequence_store_id: str,
        upload_id: str,
        part_source: str,
        part_number: int,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UploadReadSetPartResponse, UploadReadSetPartErrorBody]:
        """Uploads a specific part of a read set into a sequence store. When you a upload a read set part with a part
        number that already exists, the new part replaces the existing one. This operation returns a JSON formatted
        response containing a string identifier that is used to confirm that parts are being added to the intended
        upload. For more information, see Direct upload to a sequence store in the Amazon Web Services HealthOmics User
        Guide.

        Args:
            sequence_store_id: The Sequence Store ID used for the multipart upload.
            upload_id: The ID for the initiated multipart upload.
            part_source: The source file for an upload part.
            part_number: The number of the part being uploaded.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sequencestore/{sequenceStoreId}/upload/{uploadId}/part"),
            path_params=[param[str]("sequenceStoreId", sequence_store_id), param[str]("uploadId", upload_id)],
            query_params=[param[str]("partSource", part_source), param[int]("partNumber", part_number)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UploadReadSetPartResponse],
            error_mapper=upload_read_set_part_error_mapper,
            request_options=request_options,
        )
