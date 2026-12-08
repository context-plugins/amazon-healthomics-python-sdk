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
from ..errors.create_annotation_store_version_error import (
    CreateAnnotationStoreVersionErrorBody,
    create_annotation_store_version_error_mapper,
)
from ..errors.create_workflow_version_error import CreateWorkflowVersionErrorBody, create_workflow_version_error_mapper
from ..errors.delete_annotation_store_versions2_error import (
    DeleteAnnotationStoreVersions2ErrorBody,
    delete_annotation_store_versions2_error_mapper,
)
from ..errors.delete_workflow_version_error import DeleteWorkflowVersionErrorBody, delete_workflow_version_error_mapper
from ..errors.get_annotation_store_version_error import (
    GetAnnotationStoreVersionErrorBody,
    get_annotation_store_version_error_mapper,
)
from ..errors.get_workflow_version_error import GetWorkflowVersionErrorBody, get_workflow_version_error_mapper
from ..errors.list_annotation_store_versions2_error import (
    ListAnnotationStoreVersions2ErrorBody,
    list_annotation_store_versions2_error_mapper,
)
from ..errors.list_workflow_versions_error import ListWorkflowVersionsErrorBody, list_workflow_versions_error_mapper
from ..errors.update_annotation_store_version_error import (
    UpdateAnnotationStoreVersionErrorBody,
    update_annotation_store_version_error_mapper,
)
from ..errors.update_workflow_version_error import UpdateWorkflowVersionErrorBody, update_workflow_version_error_mapper
from ..models.annotation_store_version_request import AnnotationStoreVersionRequest, AnnotationStoreVersionRequestDict
from ..models.annotation_store_version_request_update_annotation_store_version import (
    AnnotationStoreVersionRequestUpdateAnnotationStoreVersion,
    AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict,
)
from ..models.annotation_store_versions_delete_request import (
    AnnotationStoreVersionsDeleteRequest,
    AnnotationStoreVersionsDeleteRequestDict,
)
from ..models.annotation_store_versions_request import (
    AnnotationStoreVersionsRequest,
    AnnotationStoreVersionsRequestDict,
)
from ..models.create_annotation_store_version_response import CreateAnnotationStoreVersionResponse
from ..models.create_workflow_version_response import CreateWorkflowVersionResponse
from ..models.delete_annotation_store_versions_response import DeleteAnnotationStoreVersionsResponse
from ..models.get_annotation_store_version_response import GetAnnotationStoreVersionResponse
from ..models.get_workflow_version_response import GetWorkflowVersionResponse
from ..models.list_annotation_store_versions_response import ListAnnotationStoreVersionsResponse
from ..models.list_workflow_versions_response import ListWorkflowVersionsResponse
from ..models.update_annotation_store_version_response import UpdateAnnotationStoreVersionResponse
from ..models.workflow_version_request import WorkflowVersionRequest, WorkflowVersionRequestDict
from ..models.workflow_version_request_update_workflow_version import (
    WorkflowVersionRequestUpdateWorkflowVersion,
    WorkflowVersionRequestUpdateWorkflowVersionDict,
)
from ..server.server import Server


class Version:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionWithRawResponse(client, server, auth)

    def create_annotation_store_version(
        self,
        name: str,
        *,
        body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAnnotationStoreVersionResponse:
        """Creates a new version of an annotation store.

        Args:
            name: The name of an annotation store version from which versions are being created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_annotation_store_version(name, body=body, request_options=request_options)
        )

    def create_workflow_version(
        self,
        workflow_id: str,
        *,
        body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkflowVersionResponse:
        """Creates a new workflow version for the workflow that you specify with the workflowId parameter. When you
        create a new version of a workflow, you need to specify the configuration for the new version. It doesn't
        inherit any configuration values from the workflow. Provide a version name that is unique for this workflow. You
        cannot change the name after HealthOmics creates the version. Don't include any personally identifiable
        information (PII) in the version name. Version names appear in the workflow version ARN. For more information,
        see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The ID of the workflow where you are creating the new version. The workflowId is not the UUID.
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
        return unwrap(
            self._with_raw_response.create_workflow_version(workflow_id, body=body, request_options=request_options)
        )

    def delete_annotation_store_versions2(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAnnotationStoreVersionsResponse:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_annotation_store_versions2(
                name, force=force, body=body, request_options=request_options
            ),
        )

    def delete_workflow_version(
        self, workflow_id: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a workflow version. Deleting a workflow version doesn't affect any ongoing runs that are using the
        workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID.
            version_name: The workflow version name.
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
            self._with_raw_response.delete_workflow_version(workflow_id, version_name, request_options=request_options)
        )

    def get_annotation_store_version(
        self, name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAnnotationStoreVersionResponse:
        """Retrieves the metadata for an annotation store version.

        Args:
            name: The name given to an annotation store version to distinguish it from others.
            version_name: The name given to an annotation store version to distinguish it from others.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_annotation_store_version(name, version_name, request_options=request_options)
        )

    def get_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkflowVersionResponse:
        """Gets information about a workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The workflow version name.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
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
            self._with_raw_response.get_workflow_version(
                workflow_id,
                version_name,
                type_=type_,
                export=export,
                workflow_owner_id=workflow_owner_id,
                request_options=request_options,
            ),
        )

    def list_annotation_store_versions2(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoreVersionsResponse:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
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
            self._with_raw_response.list_annotation_store_versions2(
                name, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def list_workflow_versions(
        self,
        workflow_id: str,
        *,
        type_: str | None = None,
        workflow_owner_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowVersionsResponse:
        """Lists the workflow versions for the specified workflow. For more information, see Workflow versioning in
        Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            type_: The workflow type.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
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
            self._with_raw_response.list_workflow_versions(
                workflow_id,
                type_=type_,
                workflow_owner_id=workflow_owner_id,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_annotation_store_version(
        self,
        name: str,
        version_name: str,
        *,
        body: (
            AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
            | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAnnotationStoreVersionResponse:
        """Updates the description of an annotation store version.

        Args:
            name: The name of an annotation store.
            version_name: The name of an annotation store version.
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
            self._with_raw_response.update_annotation_store_version(
                name, version_name, body=body, request_options=request_options
            ),
        )

    def update_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        body: (
            WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates information about the workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The name of the workflow version.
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
        return unwrap(
            self._with_raw_response.update_workflow_version(
                workflow_id, version_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> VersionWithRawResponse:
        return self._with_raw_response


class AsyncVersion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionWithRawResponse(client, server, auth)

    async def create_annotation_store_version(
        self,
        name: str,
        *,
        body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAnnotationStoreVersionResponse:
        """Creates a new version of an annotation store.

        Args:
            name: The name of an annotation store version from which versions are being created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_annotation_store_version(
                name, body=body, request_options=request_options
            ),
        )

    async def create_workflow_version(
        self,
        workflow_id: str,
        *,
        body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkflowVersionResponse:
        """Creates a new workflow version for the workflow that you specify with the workflowId parameter. When you
        create a new version of a workflow, you need to specify the configuration for the new version. It doesn't
        inherit any configuration values from the workflow. Provide a version name that is unique for this workflow. You
        cannot change the name after HealthOmics creates the version. Don't include any personally identifiable
        information (PII) in the version name. Version names appear in the workflow version ARN. For more information,
        see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The ID of the workflow where you are creating the new version. The workflowId is not the UUID.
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
        return unwrap(
            await self._with_raw_response.create_workflow_version(
                workflow_id, body=body, request_options=request_options
            ),
        )

    async def delete_annotation_store_versions2(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAnnotationStoreVersionsResponse:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_annotation_store_versions2(
                name, force=force, body=body, request_options=request_options
            ),
        )

    async def delete_workflow_version(
        self, workflow_id: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a workflow version. Deleting a workflow version doesn't affect any ongoing runs that are using the
        workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID.
            version_name: The workflow version name.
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
            await self._with_raw_response.delete_workflow_version(
                workflow_id, version_name, request_options=request_options
            ),
        )

    async def get_annotation_store_version(
        self, name: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAnnotationStoreVersionResponse:
        """Retrieves the metadata for an annotation store version.

        Args:
            name: The name given to an annotation store version to distinguish it from others.
            version_name: The name given to an annotation store version to distinguish it from others.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_annotation_store_version(
                name, version_name, request_options=request_options
            ),
        )

    async def get_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkflowVersionResponse:
        """Gets information about a workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The workflow version name.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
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
            await self._with_raw_response.get_workflow_version(
                workflow_id,
                version_name,
                type_=type_,
                export=export,
                workflow_owner_id=workflow_owner_id,
                request_options=request_options,
            ),
        )

    async def list_annotation_store_versions2(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnnotationStoreVersionsResponse:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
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
            await self._with_raw_response.list_annotation_store_versions2(
                name, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def list_workflow_versions(
        self,
        workflow_id: str,
        *,
        type_: str | None = None,
        workflow_owner_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowVersionsResponse:
        """Lists the workflow versions for the specified workflow. For more information, see Workflow versioning in
        Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            type_: The workflow type.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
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
            await self._with_raw_response.list_workflow_versions(
                workflow_id,
                type_=type_,
                workflow_owner_id=workflow_owner_id,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_annotation_store_version(
        self,
        name: str,
        version_name: str,
        *,
        body: (
            AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
            | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAnnotationStoreVersionResponse:
        """Updates the description of an annotation store version.

        Args:
            name: The name of an annotation store.
            version_name: The name of an annotation store version.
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
            await self._with_raw_response.update_annotation_store_version(
                name, version_name, body=body, request_options=request_options
            ),
        )

    async def update_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        body: (
            WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates information about the workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The name of the workflow version.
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
        return unwrap(
            await self._with_raw_response.update_workflow_version(
                workflow_id, version_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionWithRawResponse:
        return self._with_raw_response


class VersionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_annotation_store_version(
        self,
        name: str,
        *,
        body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreVersionResponse, CreateAnnotationStoreVersionErrorBody]:
        """Creates a new version of an annotation store.

        Args:
            name: The name of an annotation store version from which versions are being created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/version"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAnnotationStoreVersionResponse],
            error_mapper=create_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    def create_workflow_version(
        self,
        workflow_id: str,
        *,
        body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowVersionResponse, CreateWorkflowVersionErrorBody]:
        """Creates a new workflow version for the workflow that you specify with the workflowId parameter. When you
        create a new version of a workflow, you need to specify the configuration for the new version. It doesn't
        inherit any configuration values from the workflow. Provide a version name that is unique for this workflow. You
        cannot change the name after HealthOmics creates the version. Don't include any personally identifiable
        information (PII) in the version name. Version names appear in the workflow version ARN. For more information,
        see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The ID of the workflow where you are creating the new version. The workflowId is not the UUID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{workflowId}/version"),
            path_params=[param[str]("workflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowVersionRequest | WorkflowVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkflowVersionResponse],
            error_mapper=create_workflow_version_error_mapper,
            request_options=request_options,
        )

    def delete_annotation_store_versions2(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersions2ErrorBody]:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions/delete"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAnnotationStoreVersionsResponse],
            error_mapper=delete_annotation_store_versions2_error_mapper,
            request_options=request_options,
        )

    def delete_workflow_version(
        self, workflow_id: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteWorkflowVersionErrorBody]:
        """Deletes a workflow version. Deleting a workflow version doesn't affect any ongoing runs that are using the
        workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID.
            version_name: The workflow version name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_workflow_version_error_mapper,
            request_options=request_options,
        )

    def get_annotation_store_version(
        self, name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreVersionResponse, GetAnnotationStoreVersionErrorBody]:
        """Retrieves the metadata for an annotation store version.

        Args:
            name: The name given to an annotation store version to distinguish it from others.
            version_name: The name given to an annotation store version to distinguish it from others.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/annotationStore/{name}/version/{versionName}"),
            path_params=[param[str]("name", name), param[str]("versionName", version_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAnnotationStoreVersionResponse],
            error_mapper=get_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    def get_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkflowVersionResponse, GetWorkflowVersionErrorBody]:
        """Gets information about a workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The workflow version name.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            query_params=[
                param[str | None]("type", type_),
                param[list[str] | None]("export", export),
                param[str | None]("workflowOwnerId", workflow_owner_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowVersionResponse],
            error_mapper=get_workflow_version_error_mapper,
            request_options=request_options,
        )

    def list_annotation_store_versions2(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersions2ErrorBody]:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions"),
            path_params=[param[str]("name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnnotationStoreVersionsResponse],
            error_mapper=list_annotation_store_versions2_error_mapper,
            request_options=request_options,
        )

    def list_workflow_versions(
        self,
        workflow_id: str,
        *,
        type_: str | None = None,
        workflow_owner_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowVersionsResponse, ListWorkflowVersionsErrorBody]:
        """Lists the workflow versions for the specified workflow. For more information, see Workflow versioning in
        Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            type_: The workflow type.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{workflowId}/version"),
            path_params=[param[str]("workflowId", workflow_id)],
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("workflowOwnerId", workflow_owner_id),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowVersionsResponse],
            error_mapper=list_workflow_versions_error_mapper,
            request_options=request_options,
        )

    def update_annotation_store_version(
        self,
        name: str,
        version_name: str,
        *,
        body: (
            AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
            | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreVersionResponse, UpdateAnnotationStoreVersionErrorBody]:
        """Updates the description of an annotation store version.

        Args:
            name: The name of an annotation store.
            version_name: The name of an annotation store version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/version/{versionName}"),
            path_params=[param[str]("name", name), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
                    | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAnnotationStoreVersionResponse],
            error_mapper=update_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    def update_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        body: (
            WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateWorkflowVersionErrorBody]:
        """Updates information about the workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The name of the workflow version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_workflow_version_error_mapper,
            request_options=request_options,
        )


class AsyncVersionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_annotation_store_version(
        self,
        name: str,
        *,
        body: AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAnnotationStoreVersionResponse, CreateAnnotationStoreVersionErrorBody]:
        """Creates a new version of an annotation store.

        Args:
            name: The name of an annotation store version from which versions are being created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/version"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionRequest | AnnotationStoreVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAnnotationStoreVersionResponse],
            error_mapper=create_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    async def create_workflow_version(
        self,
        workflow_id: str,
        *,
        body: WorkflowVersionRequest | WorkflowVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowVersionResponse, CreateWorkflowVersionErrorBody]:
        """Creates a new workflow version for the workflow that you specify with the workflowId parameter. When you
        create a new version of a workflow, you need to specify the configuration for the new version. It doesn't
        inherit any configuration values from the workflow. Provide a version name that is unique for this workflow. You
        cannot change the name after HealthOmics creates the version. Don't include any personally identifiable
        information (PII) in the version name. Version names appear in the workflow version ARN. For more information,
        see Workflow versioning in Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The ID of the workflow where you are creating the new version. The workflowId is not the UUID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{workflowId}/version"),
            path_params=[param[str]("workflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowVersionRequest | WorkflowVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkflowVersionResponse],
            error_mapper=create_workflow_version_error_mapper,
            request_options=request_options,
        )

    async def delete_annotation_store_versions2(
        self,
        name: str,
        *,
        force: str | None = None,
        body: AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAnnotationStoreVersionsResponse, DeleteAnnotationStoreVersions2ErrorBody]:
        """Deletes one or multiple versions of an annotation store.

        Args:
            name: The name of the annotation store from which versions are being deleted.
            force: Forces the deletion of an annotation store version when imports are in-progress..
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions/delete"),
            path_params=[param[str]("name", name)],
            query_params=[param[str | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsDeleteRequest | AnnotationStoreVersionsDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAnnotationStoreVersionsResponse],
            error_mapper=delete_annotation_store_versions2_error_mapper,
            request_options=request_options,
        )

    async def delete_workflow_version(
        self, workflow_id: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteWorkflowVersionErrorBody]:
        """Deletes a workflow version. Deleting a workflow version doesn't affect any ongoing runs that are using the
        workflow version. For more information, see Workflow versioning in Amazon Web Services HealthOmics in the Amazon
        Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID.
            version_name: The workflow version name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_workflow_version_error_mapper,
            request_options=request_options,
        )

    async def get_annotation_store_version(
        self, name: str, version_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAnnotationStoreVersionResponse, GetAnnotationStoreVersionErrorBody]:
        """Retrieves the metadata for an annotation store version.

        Args:
            name: The name given to an annotation store version to distinguish it from others.
            version_name: The name given to an annotation store version to distinguish it from others.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/annotationStore/{name}/version/{versionName}"),
            path_params=[param[str]("name", name), param[str]("versionName", version_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAnnotationStoreVersionResponse],
            error_mapper=get_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    async def get_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkflowVersionResponse, GetWorkflowVersionErrorBody]:
        """Gets information about a workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The workflow version name.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            query_params=[
                param[str | None]("type", type_),
                param[list[str] | None]("export", export),
                param[str | None]("workflowOwnerId", workflow_owner_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowVersionResponse],
            error_mapper=get_workflow_version_error_mapper,
            request_options=request_options,
        )

    async def list_annotation_store_versions2(
        self,
        name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnnotationStoreVersionsResponse, ListAnnotationStoreVersions2ErrorBody]:
        """Lists the versions of an annotation store.

        Args:
            name: The name of an annotation store.
            max_results: The maximum number of annotation store versions to return in one page of results.
            next_token: Specifies the pagination token from a previous request to retrieve the next page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/versions"),
            path_params=[param[str]("name", name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AnnotationStoreVersionsRequest | AnnotationStoreVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnnotationStoreVersionsResponse],
            error_mapper=list_annotation_store_versions2_error_mapper,
            request_options=request_options,
        )

    async def list_workflow_versions(
        self,
        workflow_id: str,
        *,
        type_: str | None = None,
        workflow_owner_id: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowVersionsResponse, ListWorkflowVersionsErrorBody]:
        """Lists the workflow versions for the specified workflow. For more information, see Workflow versioning in
        Amazon Web Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            type_: The workflow type.
            workflow_owner_id: The 12-digit account ID of the workflow owner. The workflow owner ID can be retrieved
                using the GetShare API operation. If you are the workflow owner, you do not need to include this ID.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{workflowId}/version"),
            path_params=[param[str]("workflowId", workflow_id)],
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("workflowOwnerId", workflow_owner_id),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowVersionsResponse],
            error_mapper=list_workflow_versions_error_mapper,
            request_options=request_options,
        )

    async def update_annotation_store_version(
        self,
        name: str,
        version_name: str,
        *,
        body: (
            AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
            | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAnnotationStoreVersionResponse, UpdateAnnotationStoreVersionErrorBody]:
        """Updates the description of an annotation store version.

        Args:
            name: The name of an annotation store.
            version_name: The name of an annotation store version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/annotationStore/{name}/version/{versionName}"),
            path_params=[param[str]("name", name), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnnotationStoreVersionRequestUpdateAnnotationStoreVersion
                    | AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAnnotationStoreVersionResponse],
            error_mapper=update_annotation_store_version_error_mapper,
            request_options=request_options,
        )

    async def update_workflow_version(
        self,
        workflow_id: str,
        version_name: str,
        *,
        body: (
            WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateWorkflowVersionErrorBody]:
        """Updates information about the workflow version. For more information, see Workflow versioning in Amazon Web
        Services HealthOmics in the Amazon Web Services HealthOmics User Guide.

        Args:
            workflow_id: The workflow's ID. The workflowId is not the UUID.
            version_name: The name of the workflow version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{workflowId}/version/{versionName}"),
            path_params=[param[str]("workflowId", workflow_id), param[str]("versionName", version_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WorkflowVersionRequestUpdateWorkflowVersion | WorkflowVersionRequestUpdateWorkflowVersionDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_workflow_version_error_mapper,
            request_options=request_options,
        )
