from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_registry_map import ContainerRegistryMap, ContainerRegistryMapDict
from .definition_repository import DefinitionRepository, DefinitionRepositoryDict
from .workflow_parameter import WorkflowParameter, WorkflowParameterDict


class WorkflowVersionRequest(SdkBaseModel):
    version_name: str = Field(alias="versionName")
    """A name for the workflow version. Provide a version name that is unique for this workflow. You cannot change the
    name after HealthOmics creates the version. The version name must start with a letter or number and it can include
    upper-case and lower-case letters, numbers, hyphens, periods and underscores. The maximum length is 64 characters.
    You can use a simple naming scheme, such as version1, version2, version3. You can also match your workflow versions
    with your own internal versioning conventions, such as 2.7.0, 2.7.1, 2.7.2."""

    definition_zip: Optional[str] = Field(default=UNSET, alias="definitionZip")
    """A ZIP archive containing the main workflow definition file and dependencies that it imports for this workflow
    version. You can use a file with a ://fileb prefix instead of the Base64 string. For more information, see Workflow
    definition requirements in the Amazon Web Services HealthOmics User Guide."""

    definition_uri: Optional[str] = Field(default=UNSET, alias="definitionUri")
    """The S3 URI of a definition for this workflow version. The S3 bucket must be in the same region as this workflow
    version."""

    accelerators: Optional[str] = UNSET
    """The computational accelerator for this workflow version."""

    description: Optional[str] = UNSET
    """A description for this workflow version."""

    engine: Optional[str] = UNSET
    """The workflow engine for this workflow version. This is only required if you have workflow definition files from
    more than one engine in your zip file. Otherwise, the service can detect the engine automatically from your workflow
    definition."""

    main: Optional[str] = UNSET
    """The path of the main definition file for this workflow version. This parameter is not required if the ZIP archive
    contains only one workflow definition file, or if the main definition file is named “main”. An example path is:
    workflow-definition/main-file.wdl."""

    parameter_template: Optional[dict[str, WorkflowParameter]] = Field(default=UNSET, alias="parameterTemplate")
    """A parameter template for this workflow version. If this field is blank, Amazon Web Services HealthOmics will
    automatically parse the parameter template values from your workflow definition file. To override these service
    generated default values, provide a parameter template. To view an example of a parameter template, see Parameter
    template files in the Amazon Web Services HealthOmics User Guide."""

    request_id: str = Field(alias="requestId")
    """An idempotency token to ensure that duplicate workflows are not created when Amazon Web Services HealthOmics
    submits retry requests."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The default storage type for runs that use this workflow version. The storageType can be overridden at run time.
    DYNAMIC storage dynamically scales the storage up or down, based on file system utilization. STATIC storage
    allocates a fixed amount of storage. For more information about dynamic and static storage types, see Run storage
    types in the Amazon Web Services HealthOmics User Guide."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The default static storage capacity (in gibibytes) for runs that use this workflow version. The storageCapacity
    can be overwritten at run time. The storage capacity is not required for runs with a DYNAMIC storage type."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for this workflow version. You can define up to 50 tags for the workflow. For more information, see Adding a
    tag in the Amazon Web Services HealthOmics User Guide."""

    workflow_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="workflowBucketOwnerId")
    """Amazon Web Services Id of the owner of the S3 bucket that contains the workflow definition. You need to specify
    this parameter if your account is not the bucket owner."""

    container_registry_map: Optional[ContainerRegistryMap] = Field(default=UNSET, alias="containerRegistryMap")
    container_registry_map_uri: Optional[str] = Field(default=UNSET, alias="containerRegistryMapUri")
    """(Optional) URI of the S3 location for the registry mapping file."""

    readme_markdown: Optional[str] = Field(default=UNSET, alias="readmeMarkdown")
    """The markdown content for the workflow version's README file. This provides documentation and usage information
    for users of this specific workflow version."""

    parameter_template_path: Optional[str] = Field(default=UNSET, alias="parameterTemplatePath")
    """The path to the workflow version parameter template JSON file within the repository. This file defines the input
    parameters for runs that use this workflow version. If not specified, the workflow version will be created without a
    parameter template."""

    readme_path: Optional[str] = Field(default=UNSET, alias="readmePath")
    """The path to the workflow version README markdown file within the repository. This file provides documentation and
    usage information for the workflow. If not specified, the README.md file from the root directory of the repository
    will be used."""

    definition_repository: Optional[DefinitionRepository] = Field(default=UNSET, alias="definitionRepository")
    readme_uri: Optional[str] = Field(default=UNSET, alias="readmeUri")
    """The S3 URI of the README file for the workflow version. This file provides documentation and usage information
    for the workflow version. Requirements include: The S3 URI must begin with s3://USER-OWNED-BUCKET/ The requester
    must have access to the S3 bucket and object. The max README content length is 500 KiB."""


class WorkflowVersionRequestDict(TypedDict):
    version_name: str
    definition_zip: NotRequired[str]
    definition_uri: NotRequired[str]
    accelerators: NotRequired[str]
    description: NotRequired[str]
    engine: NotRequired[str]
    main: NotRequired[str]
    parameter_template: NotRequired[dict[str, WorkflowParameterDict]]
    request_id: str
    storage_type: NotRequired[str]
    storage_capacity: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    workflow_bucket_owner_id: NotRequired[str]
    container_registry_map: NotRequired[ContainerRegistryMapDict]
    container_registry_map_uri: NotRequired[str]
    readme_markdown: NotRequired[str]
    parameter_template_path: NotRequired[str]
    readme_path: NotRequired[str]
    definition_repository: NotRequired[DefinitionRepositoryDict]
    readme_uri: NotRequired[str]
