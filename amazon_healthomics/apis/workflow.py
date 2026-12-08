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
from ..errors.create_workflow_error import CreateWorkflowErrorBody, create_workflow_error_mapper
from ..errors.delete_workflow_error import DeleteWorkflowErrorBody, delete_workflow_error_mapper
from ..errors.get_workflow_error import GetWorkflowErrorBody, get_workflow_error_mapper
from ..errors.list_workflows_error import ListWorkflowsErrorBody, list_workflows_error_mapper
from ..errors.update_workflow_error import UpdateWorkflowErrorBody, update_workflow_error_mapper
from ..models.create_workflow_response import CreateWorkflowResponse
from ..models.get_workflow_response import GetWorkflowResponse
from ..models.list_workflows_response import ListWorkflowsResponse
from ..models.workflow_request import WorkflowRequest, WorkflowRequestDict
from ..models.workflow_request_update_workflow import WorkflowRequestUpdateWorkflow, WorkflowRequestUpdateWorkflowDict
from ..server.server import Server


class Workflow:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkflowWithRawResponse(client, server, auth)

    def create_workflow(
        self,
        *,
        body: WorkflowRequest | WorkflowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkflowResponse:
        """Creates a private workflow. Before you create a private workflow, you must create and configure these
        required resources: Workflow definition file: A workflow definition file written in WDL, Nextflow, or CWL. The
        workflow definition specifies the inputs and outputs for runs that use the workflow. It also includes
        specifications for the runs and run tasks for your workflow, including compute and memory requirements. The
        workflow definition file must be in .zip format. For more information, see Workflow definition files in Amazon
        Web Services HealthOmics. You can use Amazon Q CLI to build and validate your workflow definition files in WDL,
        Nextflow, and CWL. For more information, see Example prompts for Amazon Q CLI and the Amazon Web Services
        HealthOmics Agentic generative AI tutorial on GitHub. (Optional) Parameter template file: A parameter template
        file written in JSON. Create the file to define the run parameters, or Amazon Web Services HealthOmics generates
        the parameter template for you. For more information, see Parameter template files for HealthOmics workflows.
        ECR container images: Create container images for the workflow in a private ECR repository, or synchronize
        images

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
        return unwrap(self._with_raw_response.create_workflow(body=body, request_options=request_options))

    def delete_workflow(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a workflow by specifying its ID. This operation returns a response with no body if the deletion is
        successful. To verify that the workflow is deleted: Use ListWorkflows to confirm the workflow no longer appears
        in the list. Use GetWorkflow to verify the workflow cannot be found.

        Args:
            id_: The workflow's ID.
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
        return unwrap(self._with_raw_response.delete_workflow(id_, request_options=request_options))

    def get_workflow(
        self,
        id_: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWorkflowResponse:
        """Gets all information about a workflow using its ID. If a workflow is shared with you, you cannot export the
        workflow. For more information about your workflow status, see Verify the workflow status in the Amazon Web
        Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The ID of the workflow owner.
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
            self._with_raw_response.get_workflow(
                id_, type_=type_, export=export, workflow_owner_id=workflow_owner_id, request_options=request_options
            ),
        )

    def list_workflows(
        self,
        *,
        type_: str | None = None,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Retrieves a list of existing workflows. You can filter for specific workflows by their name and type. Using
        the type parameter, specify PRIVATE to retrieve a list of private workflows or specify READY2RUN for a list of
        all Ready2Run workflows. If you do not specify the type of workflow, this operation returns a list of existing
        workflows.

        Args:
            type_: Filter the list by workflow type.
            name: Filter the list by workflow name.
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
            self._with_raw_response.list_workflows(
                type_=type_,
                name=name,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_workflow(
        self,
        id_: str,
        *,
        body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates information about a workflow. You can update the following workflow information: Name Description
        Default storage type Default storage capacity (with workflow ID) This operation returns a response with no body
        if the operation is successful. You can check the workflow updates by calling the GetWorkflow API operation. For
        more information, see Update a private workflow in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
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
        return unwrap(self._with_raw_response.update_workflow(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WorkflowWithRawResponse:
        return self._with_raw_response


class AsyncWorkflow:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkflowWithRawResponse(client, server, auth)

    async def create_workflow(
        self,
        *,
        body: WorkflowRequest | WorkflowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkflowResponse:
        """Creates a private workflow. Before you create a private workflow, you must create and configure these
        required resources: Workflow definition file: A workflow definition file written in WDL, Nextflow, or CWL. The
        workflow definition specifies the inputs and outputs for runs that use the workflow. It also includes
        specifications for the runs and run tasks for your workflow, including compute and memory requirements. The
        workflow definition file must be in .zip format. For more information, see Workflow definition files in Amazon
        Web Services HealthOmics. You can use Amazon Q CLI to build and validate your workflow definition files in WDL,
        Nextflow, and CWL. For more information, see Example prompts for Amazon Q CLI and the Amazon Web Services
        HealthOmics Agentic generative AI tutorial on GitHub. (Optional) Parameter template file: A parameter template
        file written in JSON. Create the file to define the run parameters, or Amazon Web Services HealthOmics generates
        the parameter template for you. For more information, see Parameter template files for HealthOmics workflows.
        ECR container images: Create container images for the workflow in a private ECR repository, or synchronize
        images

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
        return unwrap(await self._with_raw_response.create_workflow(body=body, request_options=request_options))

    async def delete_workflow(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a workflow by specifying its ID. This operation returns a response with no body if the deletion is
        successful. To verify that the workflow is deleted: Use ListWorkflows to confirm the workflow no longer appears
        in the list. Use GetWorkflow to verify the workflow cannot be found.

        Args:
            id_: The workflow's ID.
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
        return unwrap(await self._with_raw_response.delete_workflow(id_, request_options=request_options))

    async def get_workflow(
        self,
        id_: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWorkflowResponse:
        """Gets all information about a workflow using its ID. If a workflow is shared with you, you cannot export the
        workflow. For more information about your workflow status, see Verify the workflow status in the Amazon Web
        Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The ID of the workflow owner.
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
            await self._with_raw_response.get_workflow(
                id_, type_=type_, export=export, workflow_owner_id=workflow_owner_id, request_options=request_options
            ),
        )

    async def list_workflows(
        self,
        *,
        type_: str | None = None,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Retrieves a list of existing workflows. You can filter for specific workflows by their name and type. Using
        the type parameter, specify PRIVATE to retrieve a list of private workflows or specify READY2RUN for a list of
        all Ready2Run workflows. If you do not specify the type of workflow, this operation returns a list of existing
        workflows.

        Args:
            type_: Filter the list by workflow type.
            name: Filter the list by workflow name.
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
            await self._with_raw_response.list_workflows(
                type_=type_,
                name=name,
                starting_token=starting_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_workflow(
        self,
        id_: str,
        *,
        body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates information about a workflow. You can update the following workflow information: Name Description
        Default storage type Default storage capacity (with workflow ID) This operation returns a response with no body
        if the operation is successful. You can check the workflow updates by calling the GetWorkflow API operation. For
        more information, see Update a private workflow in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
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
        return unwrap(await self._with_raw_response.update_workflow(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWorkflowWithRawResponse:
        return self._with_raw_response


class WorkflowWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workflow(
        self,
        *,
        body: WorkflowRequest | WorkflowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]:
        """Creates a private workflow. Before you create a private workflow, you must create and configure these
        required resources: Workflow definition file: A workflow definition file written in WDL, Nextflow, or CWL. The
        workflow definition specifies the inputs and outputs for runs that use the workflow. It also includes
        specifications for the runs and run tasks for your workflow, including compute and memory requirements. The
        workflow definition file must be in .zip format. For more information, see Workflow definition files in Amazon
        Web Services HealthOmics. You can use Amazon Q CLI to build and validate your workflow definition files in WDL,
        Nextflow, and CWL. For more information, see Example prompts for Amazon Q CLI and the Amazon Web Services
        HealthOmics Agentic generative AI tutorial on GitHub. (Optional) Parameter template file: A parameter template
        file written in JSON. Create the file to define the run parameters, or Amazon Web Services HealthOmics generates
        the parameter template for you. For more information, see Parameter template files for HealthOmics workflows.
        ECR container images: Create container images for the workflow in a private ECR repository, or synchronize
        images

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowRequest | WorkflowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkflowResponse],
            error_mapper=create_workflow_error_mapper,
            request_options=request_options,
        )

    def delete_workflow(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteWorkflowErrorBody]:
        """Deletes a workflow by specifying its ID. This operation returns a response with no body if the deletion is
        successful. To verify that the workflow is deleted: Use ListWorkflows to confirm the workflow no longer appears
        in the list. Use GetWorkflow to verify the workflow cannot be found.

        Args:
            id_: The workflow's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    def get_workflow(
        self,
        id_: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Gets all information about a workflow using its ID. If a workflow is shared with you, you cannot export the
        workflow. For more information about your workflow status, see Verify the workflow status in the Amazon Web
        Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The ID of the workflow owner.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("type", type_),
                param[list[str] | None]("export", export),
                param[str | None]("workflowOwnerId", workflow_owner_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    def list_workflows(
        self,
        *,
        type_: str | None = None,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Retrieves a list of existing workflows. You can filter for specific workflows by their name and type. Using
        the type parameter, specify PRIVATE to retrieve a list of private workflows or specify READY2RUN for a list of
        all Ready2Run workflows. If you do not specify the type of workflow, this operation returns a list of existing
        workflows.

        Args:
            type_: Filter the list by workflow type.
            name: Filter the list by workflow name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow"),
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("name", name),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )

    def update_workflow(
        self,
        id_: str,
        *,
        body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateWorkflowErrorBody]:
        """Updates information about a workflow. You can update the following workflow information: Name Description
        Default storage type Default storage capacity (with workflow ID) This operation returns a response with no body
        if the operation is successful. You can check the workflow updates by calling the GetWorkflow API operation. For
        more information, see Update a private workflow in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_workflow_error_mapper,
            request_options=request_options,
        )


class AsyncWorkflowWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workflow(
        self,
        *,
        body: WorkflowRequest | WorkflowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]:
        """Creates a private workflow. Before you create a private workflow, you must create and configure these
        required resources: Workflow definition file: A workflow definition file written in WDL, Nextflow, or CWL. The
        workflow definition specifies the inputs and outputs for runs that use the workflow. It also includes
        specifications for the runs and run tasks for your workflow, including compute and memory requirements. The
        workflow definition file must be in .zip format. For more information, see Workflow definition files in Amazon
        Web Services HealthOmics. You can use Amazon Q CLI to build and validate your workflow definition files in WDL,
        Nextflow, and CWL. For more information, see Example prompts for Amazon Q CLI and the Amazon Web Services
        HealthOmics Agentic generative AI tutorial on GitHub. (Optional) Parameter template file: A parameter template
        file written in JSON. Create the file to define the run parameters, or Amazon Web Services HealthOmics generates
        the parameter template for you. For more information, see Parameter template files for HealthOmics workflows.
        ECR container images: Create container images for the workflow in a private ECR repository, or synchronize
        images

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowRequest | WorkflowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkflowResponse],
            error_mapper=create_workflow_error_mapper,
            request_options=request_options,
        )

    async def delete_workflow(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteWorkflowErrorBody]:
        """Deletes a workflow by specifying its ID. This operation returns a response with no body if the deletion is
        successful. To verify that the workflow is deleted: Use ListWorkflows to confirm the workflow no longer appears
        in the list. Use GetWorkflow to verify the workflow cannot be found.

        Args:
            id_: The workflow's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    async def get_workflow(
        self,
        id_: str,
        *,
        type_: str | None = None,
        export: list[str] | None = None,
        workflow_owner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Gets all information about a workflow using its ID. If a workflow is shared with you, you cannot export the
        workflow. For more information about your workflow status, see Verify the workflow status in the Amazon Web
        Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            type_: The workflow's type.
            export: The export format for the workflow.
            workflow_owner_id: The ID of the workflow owner.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("type", type_),
                param[list[str] | None]("export", export),
                param[str | None]("workflowOwnerId", workflow_owner_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_workflows(
        self,
        *,
        type_: str | None = None,
        name: str | None = None,
        starting_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Retrieves a list of existing workflows. You can filter for specific workflows by their name and type. Using
        the type parameter, specify PRIVATE to retrieve a list of private workflows or specify READY2RUN for a list of
        all Ready2Run workflows. If you do not specify the type of workflow, this operation returns a list of existing
        workflows.

        Args:
            type_: Filter the list by workflow type.
            name: Filter the list by workflow name.
            starting_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of workflows to return in one page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workflow"),
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("name", name),
                param[str | None]("startingToken", starting_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )

    async def update_workflow(
        self,
        id_: str,
        *,
        body: WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateWorkflowErrorBody]:
        """Updates information about a workflow. You can update the following workflow information: Name Description
        Default storage type Default storage capacity (with workflow ID) This operation returns a response with no body
        if the operation is successful. You can check the workflow updates by calling the GetWorkflow API operation. For
        more information, see Update a private workflow in the Amazon Web Services HealthOmics User Guide.

        Args:
            id_: The workflow's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workflow/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkflowRequestUpdateWorkflow | WorkflowRequestUpdateWorkflowDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_workflow_error_mapper,
            request_options=request_options,
        )
