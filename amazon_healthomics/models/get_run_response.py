from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .configuration_details import ConfigurationDetails, ConfigurationDetailsDict
from .run_log_location import RunLogLocation, RunLogLocationDict
from .vpc_config_response import VpcConfigResponse, VpcConfigResponseDict


class GetRunResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The run's ARN."""

    id: Optional[str] = UNSET
    """The run's ID."""

    cache_id: Optional[str] = Field(default=UNSET, alias="cacheId")
    """The run cache associated with the run."""

    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """The run cache behavior for the run."""

    engine_version: Optional[str] = Field(default=UNSET, alias="engineVersion")
    """The actual Nextflow engine version that Amazon Web Services HealthOmics used for the run. The other workflow
    definition languages don't provide a value for this field."""

    status: Optional[str] = UNSET
    """The run's status."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The run's workflow ID."""

    workflow_type: Optional[str] = Field(default=UNSET, alias="workflowType")
    """The run's workflow type."""

    run_id: Optional[str] = Field(default=UNSET, alias="runId")
    """The run's ID."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The run's service role ARN."""

    name: Optional[str] = UNSET
    """The run's name."""

    run_group_id: Optional[str] = Field(default=UNSET, alias="runGroupId")
    """The run's group ID."""

    batch_id: Optional[str] = Field(default=UNSET, alias="batchId")
    """The run's batch ID."""

    priority: Optional[int] = UNSET
    """The run's priority."""

    definition: Optional[str] = UNSET
    """The run's definition."""

    digest: Optional[str] = UNSET
    """The run's digest."""

    parameters: Optional[dict[str, Any]] = UNSET
    """The run's parameters."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The run's storage capacity in gibibytes. For dynamic storage, after the run has completed, this value is the
    maximum amount of storage used during the run."""

    output_uri: Optional[str] = Field(default=UNSET, alias="outputUri")
    """The run's output URI."""

    log_level: Optional[str] = Field(default=UNSET, alias="logLevel")
    """The run's log level."""

    resource_digests: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceDigests")
    """The run's resource digests."""

    started_by: Optional[str] = Field(default=UNSET, alias="startedBy")
    """Who started the run."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the run was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """When the run started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stopTime")
    """The run's stop time."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The run's status message."""

    tags: Optional[dict[str, str]] = UNSET
    """The run's tags."""

    accelerators: Optional[str] = UNSET
    """The computational accelerator used to run the workflow."""

    retention_mode: Optional[str] = Field(default=UNSET, alias="retentionMode")
    """The run's retention mode."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason a run has failed."""

    log_location: Optional[RunLogLocation] = Field(default=UNSET, alias="logLocation")
    uuid: Optional[str] = UNSET
    """The universally unique identifier for a run."""

    run_output_uri: Optional[str] = Field(default=UNSET, alias="runOutputUri")
    """The destination for workflow outputs."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The run's storage type."""

    workflow_owner_id: Optional[str] = Field(default=UNSET, alias="workflowOwnerId")
    """The ID of the workflow owner."""

    workflow_version_name: Optional[str] = Field(default=UNSET, alias="workflowVersionName")
    """The workflow version name."""

    workflow_uuid: Optional[str] = Field(default=UNSET, alias="workflowUuid")
    """The universally unique identifier (UUID) value for the workflow."""

    networking_mode: Optional[str] = Field(default=UNSET, alias="networkingMode")
    """Configuration for run networking behavior. If absent, this will default to RESTRICTED."""

    scratch_storage_mode: Optional[str] = Field(default=UNSET, alias="scratchStorageMode")
    """Optional configuration for enabling scratch ephemeral storage mounted at /tmp. If absent, this will default to
    SHARED. This configuration is applicable only for CPU tasks. For tasks using GPUs, scratch storage is always
    LOCAL."""

    configuration: Optional[ConfigurationDetails] = UNSET
    vpc_config: Optional[VpcConfigResponse] = Field(default=UNSET, alias="vpcConfig")
    engine_settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="engineSettings")
    """The engine-specific settings for the workflow run."""

    session_policy: Optional[str] = Field(default=UNSET, alias="sessionPolicy")
    """Inline policy json for scoping down permissions via a session policy on the IAM role."""

    output_uri_prefix_mode: Optional[str] = Field(default=UNSET, alias="outputUriPrefixMode")
    """The service returns the value that the StartRun request specified for outputUriPrefixMode. The service returns
    SERVICE_DEFINED if the request did not specify a value."""


class GetRunResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    cache_id: NotRequired[str]
    cache_behavior: NotRequired[str]
    engine_version: NotRequired[str]
    status: NotRequired[str]
    workflow_id: NotRequired[str]
    workflow_type: NotRequired[str]
    run_id: NotRequired[str]
    role_arn: NotRequired[str]
    name: NotRequired[str]
    run_group_id: NotRequired[str]
    batch_id: NotRequired[str]
    priority: NotRequired[int]
    definition: NotRequired[str]
    digest: NotRequired[str]
    parameters: NotRequired[dict[str, Any]]
    storage_capacity: NotRequired[int]
    output_uri: NotRequired[str]
    log_level: NotRequired[str]
    resource_digests: NotRequired[dict[str, str]]
    started_by: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
    status_message: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    accelerators: NotRequired[str]
    retention_mode: NotRequired[str]
    failure_reason: NotRequired[str]
    log_location: NotRequired[RunLogLocationDict]
    uuid: NotRequired[str]
    run_output_uri: NotRequired[str]
    storage_type: NotRequired[str]
    workflow_owner_id: NotRequired[str]
    workflow_version_name: NotRequired[str]
    workflow_uuid: NotRequired[str]
    networking_mode: NotRequired[str]
    scratch_storage_mode: NotRequired[str]
    configuration: NotRequired[ConfigurationDetailsDict]
    vpc_config: NotRequired[VpcConfigResponseDict]
    engine_settings: NotRequired[dict[str, Any]]
    session_policy: NotRequired[str]
    output_uri_prefix_mode: NotRequired[str]
