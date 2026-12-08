from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultRunSetting(SdkBaseModel):
    workflow_id: str = Field(alias="workflowId")
    """The identifier of the workflow to run."""

    workflow_type: Optional[str] = Field(default=UNSET, alias="workflowType")
    """The type of the originating workflow. Batch runs are not supported with READY2RUN workflows."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that grants HealthOmics permissions to access required Amazon Web Services resources such as
    Amazon S3 and CloudWatch. The role must have the same permissions required for individual StartRun calls."""

    name: Optional[str] = UNSET
    """An optional user-friendly name applied to each workflow run. Can be overridden per run."""

    cache_id: Optional[str] = Field(default=UNSET, alias="cacheId")
    """The identifier of the run cache to associate with the runs."""

    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """The cache behavior for the runs. Requires cacheId to be set."""

    run_group_id: Optional[str] = Field(default=UNSET, alias="runGroupId")
    """The ID of the run group to contain all workflow runs in the batch."""

    priority: Optional[int] = UNSET
    """An integer priority for the workflow runs. Higher values correspond to higher priority. A value of 0 corresponds
    to the lowest priority. Can be overridden per run."""

    parameters: Optional[dict[str, Any]] = UNSET
    """Workflow parameter names and values shared across all runs. Merged with per-run parameters; run-specific values
    take precedence when keys overlap. Can be overridden per run."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The filesystem size in gibibytes (GiB) provisioned for each workflow run and shared by all tasks in that run.
    Defaults to 1200 GiB if not specified."""

    output_uri: Optional[str] = Field(default=UNSET, alias="outputUri")
    """The destination S3 URI for workflow outputs. Must begin with s3://. The roleArn must grant write permissions to
    this bucket. Can be overridden per run."""

    log_level: Optional[str] = Field(default=UNSET, alias="logLevel")
    """The verbosity level for CloudWatch Logs emitted during each run."""

    run_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="runTags")
    """Amazon Web Services tags to associate with each workflow run. Merged with per-run runTags; run-specific values
    take precedence when keys overlap."""

    retention_mode: Optional[str] = Field(default=UNSET, alias="retentionMode")
    """The retention behavior for runs after completion."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The storage type for the workflow runs."""

    workflow_owner_id: Optional[str] = Field(default=UNSET, alias="workflowOwnerId")
    """The Amazon Web Services account ID of the workflow owner, used for cross-account workflow sharing."""

    output_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="outputBucketOwnerId")
    """The expected Amazon Web Services account ID of the owner of the output S3 bucket. Can be overridden per run."""

    workflow_version_name: Optional[str] = Field(default=UNSET, alias="workflowVersionName")
    """The version name of the specified workflow."""

    networking_mode: Optional[str] = Field(default=UNSET, alias="networkingMode")
    """Optional configuration for run networking behavior. If not specified, this will default to RESTRICTED."""

    configuration_name: Optional[str] = Field(default=UNSET, alias="configurationName")
    """Optional configuration name to use for the workflow run."""

    session_policy: Optional[str] = Field(default=UNSET, alias="sessionPolicy")
    """Optional inline policy json for scoping down permissions via a session policy on the IAM role provided in the
    roleArn parameter."""

    engine_settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="engineSettings")
    """Engine-specific settings for the workflow run. Use this field to specify configuration options that are specific
    to the workflow engine (for example, Nextflow profiles)."""

    scratch_storage_mode: Optional[str] = Field(default=UNSET, alias="scratchStorageMode")
    """Optional configuration for enabling scratch ephemeral storage mounted at /tmp. If not specified, this will
    default to SHARED. This configuration is applicable only for CPU tasks. For tasks using GPUs, scratch storage is
    always LOCAL."""


class DefaultRunSettingDict(TypedDict):
    workflow_id: str
    workflow_type: NotRequired[str]
    role_arn: str
    name: NotRequired[str]
    cache_id: NotRequired[str]
    cache_behavior: NotRequired[str]
    run_group_id: NotRequired[str]
    priority: NotRequired[int]
    parameters: NotRequired[dict[str, Any]]
    storage_capacity: NotRequired[int]
    output_uri: NotRequired[str]
    log_level: NotRequired[str]
    run_tags: NotRequired[dict[str, str]]
    retention_mode: NotRequired[str]
    storage_type: NotRequired[str]
    workflow_owner_id: NotRequired[str]
    output_bucket_owner_id: NotRequired[str]
    workflow_version_name: NotRequired[str]
    networking_mode: NotRequired[str]
    configuration_name: NotRequired[str]
    session_policy: NotRequired[str]
    engine_settings: NotRequired[dict[str, Any]]
    scratch_storage_mode: NotRequired[str]
