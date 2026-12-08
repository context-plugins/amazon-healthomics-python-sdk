from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_registry_map import ContainerRegistryMap, ContainerRegistryMapDict
from .definition_repository_details import DefinitionRepositoryDetails, DefinitionRepositoryDetailsDict
from .workflow_parameter import WorkflowParameter, WorkflowParameterDict


class GetWorkflowResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The workflow's ARN."""

    id: Optional[str] = UNSET
    """The workflow's ID."""

    status: Optional[str] = UNSET
    """The workflow's status."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The workflow's type."""

    name: Optional[str] = UNSET
    """The workflow's name."""

    description: Optional[str] = UNSET
    """The workflow's description."""

    engine: Optional[str] = UNSET
    """The workflow's engine."""

    definition: Optional[str] = UNSET
    """The workflow's definition."""

    main: Optional[str] = UNSET
    """The path of the main definition file for the workflow."""

    digest: Optional[str] = UNSET
    """The workflow's digest."""

    parameter_template: Optional[dict[str, WorkflowParameter]] = Field(default=UNSET, alias="parameterTemplate")
    """The workflow's parameter template."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The default static storage capacity (in gibibytes) for runs that use this workflow or workflow version."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the workflow was created."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The workflow's status message."""

    tags: Optional[dict[str, str]] = UNSET
    """The workflow's tags."""

    metadata: Optional[dict[str, str]] = UNSET
    """Gets metadata for the workflow."""

    accelerators: Optional[str] = UNSET
    """The computational accelerator specified to run the workflow."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The default storage type for runs using this workflow."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) value for this workflow."""

    container_registry_map: Optional[ContainerRegistryMap] = Field(default=UNSET, alias="containerRegistryMap")
    readme: Optional[str] = UNSET
    """The README content for the workflow, providing documentation and usage information."""

    definition_repository_details: Optional[DefinitionRepositoryDetails] = Field(
        default=UNSET, alias="definitionRepositoryDetails"
    )
    readme_path: Optional[str] = Field(default=UNSET, alias="readmePath")
    """The path to the workflow README markdown file within the repository. This file provides documentation and usage
    information for the workflow. If not specified, the README.md file from the root directory of the repository will be
    used."""

    profiles: Optional[list[str]] = UNSET
    """The list of Nextflow profiles that are available for this workflow. Profiles allow you to select predefined
    configuration settings at runtime."""

    profile_parameter_templates: Optional[dict[str, WorkflowParameter]] = Field(
        default=UNSET, alias="profileParameterTemplates"
    )
    """A mapping of profile names to their parameter templates. Each profile defines its own set of parameters that you
    can use when starting a run with that profile."""


class GetWorkflowResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[str]
    type_: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    engine: NotRequired[str]
    definition: NotRequired[str]
    main: NotRequired[str]
    digest: NotRequired[str]
    parameter_template: NotRequired[dict[str, WorkflowParameterDict]]
    storage_capacity: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    status_message: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    metadata: NotRequired[dict[str, str]]
    accelerators: NotRequired[str]
    storage_type: NotRequired[str]
    uuid: NotRequired[str]
    container_registry_map: NotRequired[ContainerRegistryMapDict]
    readme: NotRequired[str]
    definition_repository_details: NotRequired[DefinitionRepositoryDetailsDict]
    readme_path: NotRequired[str]
    profiles: NotRequired[list[str]]
    profile_parameter_templates: NotRequired[dict[str, WorkflowParameterDict]]
