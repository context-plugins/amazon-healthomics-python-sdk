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
from ..errors.create_sequence_store2_error import CreateSequenceStore2ErrorBody, create_sequence_store2_error_mapper
from ..errors.delete_sequence_store2_error import DeleteSequenceStore2ErrorBody, delete_sequence_store2_error_mapper
from ..errors.get_sequence_store2_error import GetSequenceStore2ErrorBody, get_sequence_store2_error_mapper
from ..errors.list_sequence_stores_error import ListSequenceStoresErrorBody, list_sequence_stores_error_mapper
from ..errors.update_sequence_store_error import UpdateSequenceStoreErrorBody, update_sequence_store_error_mapper
from ..models.create_sequence_store_response import CreateSequenceStoreResponse
from ..models.get_sequence_store_response import GetSequenceStoreResponse
from ..models.list_sequence_stores_response import ListSequenceStoresResponse
from ..models.sequencestore_request import SequencestoreRequest, SequencestoreRequestDict
from ..models.sequencestore_request_update_sequence_store import (
    SequencestoreRequestUpdateSequenceStore,
    SequencestoreRequestUpdateSequenceStoreDict,
)
from ..models.sequencestores_request import SequencestoresRequest, SequencestoresRequestDict
from ..models.update_sequence_store_response import UpdateSequenceStoreResponse
from ..server.server import Server


class Sequencestores:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SequencestoresWithRawResponse(client, server, auth)

    def create_sequence_store2(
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
        return unwrap(self._with_raw_response.create_sequence_store2(body=body, request_options=request_options))

    def delete_sequence_store2(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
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
        return unwrap(self._with_raw_response.delete_sequence_store2(id_, request_options=request_options))

    def get_sequence_store2(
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
        return unwrap(self._with_raw_response.get_sequence_store2(id_, request_options=request_options))

    def list_sequence_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoresRequest | SequencestoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSequenceStoresResponse:
        """Retrieves a list of sequence stores and returns each sequence store's metadata. For more information, see
        Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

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
            self._with_raw_response.list_sequence_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def update_sequence_store(
        self,
        id_: str,
        *,
        body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSequenceStoreResponse:
        """Update one or more parameters for the sequence store.

        Args:
            id_: The ID of the sequence store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestTimeoutException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | RequestTimeoutException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_sequence_store(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SequencestoresWithRawResponse:
        return self._with_raw_response


class AsyncSequencestores:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSequencestoresWithRawResponse(client, server, auth)

    async def create_sequence_store2(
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
        return unwrap(await self._with_raw_response.create_sequence_store2(body=body, request_options=request_options))

    async def delete_sequence_store2(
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
        return unwrap(await self._with_raw_response.delete_sequence_store2(id_, request_options=request_options))

    async def get_sequence_store2(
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
        return unwrap(await self._with_raw_response.get_sequence_store2(id_, request_options=request_options))

    async def list_sequence_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoresRequest | SequencestoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSequenceStoresResponse:
        """Retrieves a list of sequence stores and returns each sequence store's metadata. For more information, see
        Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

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
            await self._with_raw_response.list_sequence_stores(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def update_sequence_store(
        self,
        id_: str,
        *,
        body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSequenceStoreResponse:
        """Update one or more parameters for the sequence store.

        Args:
            id_: The ID of the sequence store.
            body: The request body.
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
            await self._with_raw_response.update_sequence_store(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSequencestoresWithRawResponse:
        return self._with_raw_response


class SequencestoresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_sequence_store2(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStore2ErrorBody]:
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
            error_mapper=create_sequence_store2_error_mapper,
            request_options=request_options,
        )

    def delete_sequence_store2(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSequenceStore2ErrorBody]:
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
            error_mapper=delete_sequence_store2_error_mapper,
            request_options=request_options,
        )

    def get_sequence_store2(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSequenceStoreResponse, GetSequenceStore2ErrorBody]:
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
            error_mapper=get_sequence_store2_error_mapper,
            request_options=request_options,
        )

    def list_sequence_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoresRequest | SequencestoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSequenceStoresResponse, ListSequenceStoresErrorBody]:
        """Retrieves a list of sequence stores and returns each sequence store's metadata. For more information, see
        Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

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
            url_template=self._server.default("/sequencestores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoresRequest | SequencestoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSequenceStoresResponse],
            error_mapper=list_sequence_stores_error_mapper,
            request_options=request_options,
        )

    def update_sequence_store(
        self,
        id_: str,
        *,
        body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSequenceStoreResponse, UpdateSequenceStoreErrorBody]:
        """Update one or more parameters for the sequence store.

        Args:
            id_: The ID of the sequence store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSequenceStoreResponse],
            error_mapper=update_sequence_store_error_mapper,
            request_options=request_options,
        )


class AsyncSequencestoresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_sequence_store2(
        self,
        *,
        body: SequencestoreRequest | SequencestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSequenceStoreResponse, CreateSequenceStore2ErrorBody]:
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
            error_mapper=create_sequence_store2_error_mapper,
            request_options=request_options,
        )

    async def delete_sequence_store2(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSequenceStore2ErrorBody]:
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
            error_mapper=delete_sequence_store2_error_mapper,
            request_options=request_options,
        )

    async def get_sequence_store2(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSequenceStoreResponse, GetSequenceStore2ErrorBody]:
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
            error_mapper=get_sequence_store2_error_mapper,
            request_options=request_options,
        )

    async def list_sequence_stores(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SequencestoresRequest | SequencestoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSequenceStoresResponse, ListSequenceStoresErrorBody]:
        """Retrieves a list of sequence stores and returns each sequence store's metadata. For more information, see
        Creating a HealthOmics sequence store in the Amazon Web Services HealthOmics User Guide.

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
            url_template=self._server.default("/sequencestores"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SequencestoresRequest | SequencestoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSequenceStoresResponse],
            error_mapper=list_sequence_stores_error_mapper,
            request_options=request_options,
        )

    async def update_sequence_store(
        self,
        id_: str,
        *,
        body: SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSequenceStoreResponse, UpdateSequenceStoreErrorBody]:
        """Update one or more parameters for the sequence store.

        Args:
            id_: The ID of the sequence store.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/sequencestore/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SequencestoreRequestUpdateSequenceStore | SequencestoreRequestUpdateSequenceStoreDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSequenceStoreResponse],
            error_mapper=update_sequence_store_error_mapper,
            request_options=request_options,
        )
