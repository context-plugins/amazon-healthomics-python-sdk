from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_registry_map import ContainerRegistryMap, ContainerRegistryMapDict
from .definition_repository_details import DefinitionRepositoryDetails, DefinitionRepositoryDetailsDict
from .workflow_parameter import WorkflowParameter, WorkflowParameterDict


class GetWorkflowVersionResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """ARN of the workflow version."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The workflow's ID."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The workflow version name."""

    accelerators: Optional[str] = UNSET
    """The accelerator for this workflow version."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the workflow version was created."""

    description: Optional[str] = UNSET
    """Description of the workflow version."""

    definition: Optional[str] = UNSET
    """Definition of the workflow version."""

    digest: Optional[str] = UNSET
    """The workflow version's digest."""

    engine: Optional[str] = UNSET
    """The workflow engine for this workflow version."""

    main: Optional[str] = UNSET
    """The path of the main definition file for the workflow."""

    metadata: Optional[dict[str, str]] = UNSET
    """The metadata for the workflow version."""

    parameter_template: Optional[dict[str, WorkflowParameter]] = Field(default=UNSET, alias="parameterTemplate")
    """The parameter template for the workflow version."""

    status: Optional[str] = UNSET
    """The workflow version status"""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The workflow version status message"""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The default storage type for the run."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The default run storage capacity for static storage."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The workflow version type"""

    tags: Optional[dict[str, str]] = UNSET
    """The workflow version tags"""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) value for this workflow version"""

    workflow_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="workflowBucketOwnerId")
    """Amazon Web Services Id of the owner of the bucket."""

    container_registry_map: Optional[ContainerRegistryMap] = Field(default=UNSET, alias="containerRegistryMap")
    readme: Optional[str] = UNSET
    """The README content for the workflow version, providing documentation and usage information specific to this
    version."""

    definition_repository_details: Optional[DefinitionRepositoryDetails] = Field(
        default=UNSET, alias="definitionRepositoryDetails"
    )
    readme_path: Optional[str] = Field(default=UNSET, alias="readmePath")
    """The path to the workflow version README markdown file within the repository. This file provides documentation and
    usage information for the workflow. If not specified, the README.md file from the root directory of the repository
    will be used."""

    profiles: Optional[list[str]] = UNSET
    """The list of Nextflow profiles that are available for this workflow version. Profiles allow you to select
    predefined configuration settings at runtime."""

    profile_parameter_templates: Optional[dict[str, WorkflowParameter]] = Field(
        default=UNSET, alias="profileParameterTemplates"
    )
    """A mapping of profile names to their parameter templates. Each profile defines its own set of parameters that you
    can use when starting a run with that profile."""


class GetWorkflowVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    workflow_id: NotRequired[str]
    version_name: NotRequired[str]
    accelerators: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    definition: NotRequired[str]
    digest: NotRequired[str]
    engine: NotRequired[str]
    main: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
    parameter_template: NotRequired[dict[str, WorkflowParameterDict]]
    status: NotRequired[str]
    status_message: NotRequired[str]
    storage_type: NotRequired[str]
    storage_capacity: NotRequired[int]
    type_: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    uuid: NotRequired[str]
    workflow_bucket_owner_id: NotRequired[str]
    container_registry_map: NotRequired[ContainerRegistryMapDict]
    readme: NotRequired[str]
    definition_repository_details: NotRequired[DefinitionRepositoryDetailsDict]
    readme_path: NotRequired[str]
    profiles: NotRequired[list[str]]
    profile_parameter_templates: NotRequired[dict[str, WorkflowParameterDict]]
