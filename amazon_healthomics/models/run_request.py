from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunRequest(SdkBaseModel):
    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The run's workflow ID. The workflowId is not the UUID."""

    workflow_type: Optional[str] = Field(default=UNSET, alias="workflowType")
    """The run's workflow type. The workflowType must be specified if you are running a READY2RUN workflow. If you are
    running a PRIVATE workflow (default), you do not need to include the workflow type."""

    run_id: Optional[str] = Field(default=UNSET, alias="runId")
    """The ID of a run to duplicate."""

    role_arn: str = Field(alias="roleArn")
    """A service role for the run. The roleArn requires access to Amazon Web Services HealthOmics, S3, Cloudwatch logs,
    and EC2. An example roleArn is arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ. In this
    example, the Amazon Web Services account ID is 123456789012 and the role name is
    omics-service-role-serviceRole-W8O1XMPL7QZ."""

    name: Optional[str] = UNSET
    """A name for the run. This is recommended to view and organize runs in the Amazon Web Services HealthOmics console
    and CloudWatch logs."""

    cache_id: Optional[str] = Field(default=UNSET, alias="cacheId")
    """Identifier of the cache associated with this run. If you don't specify a cache ID, no task outputs are cached for
    this run."""

    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """The cache behavior for the run. You specify this value if you want to override the default behavior for the
    cache. You had set the default value when you created the cache. For more information, see Run cache behavior in the
    Amazon Web Services HealthOmics User Guide."""

    run_group_id: Optional[str] = Field(default=UNSET, alias="runGroupId")
    """The run's group ID. Use a run group to cap the compute resources (and number of concurrent runs) for the runs
    that you add to the run group."""

    priority: Optional[int] = UNSET
    """Use the run priority (highest: 1) to establish the order of runs in a run group when you start a run. If multiple
    runs share the same priority, the run that was initiated first will have the higher priority. Runs that do not
    belong to a run group can be assigned a priority. The priorities of these runs are ranked among other runs that are
    not in a run group. For more information, see Run priority in the Amazon Web Services HealthOmics User Guide."""

    parameters: Optional[dict[str, Any]] = UNSET
    """Parameters for the run. The run needs all required parameters and can include optional parameters. The run cannot
    include any parameters that are not defined in the parameter template. To retrieve parameters from the run, use the
    GetRun API operation."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The STATIC storage capacity (in gibibytes, GiB) for this run. The default run storage capacity is 1200 GiB. If
    your requested storage capacity is unavailable, the system rounds up the value to the nearest 1200 GiB multiple. If
    the requested storage capacity is still unavailable, the system rounds up the value to the nearest 2400 GiB
    multiple. This field is not required if the storage type is DYNAMIC (the system ignores any value that you
    enter)."""

    output_uri: str = Field(alias="outputUri")
    """An output S3 URI for the run. The S3 bucket must be in the same region as the workflow. The role ARN must have
    permission to write to this S3 bucket."""

    log_level: Optional[str] = Field(default=UNSET, alias="logLevel")
    """A log level for the run."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the run. You can add up to 50 tags per run. For more information, see Adding a tag in the Amazon Web
    Services HealthOmics User Guide."""

    request_id: str = Field(alias="requestId")
    """An idempotency token used to dedupe retry requests so that duplicate runs are not created."""

    retention_mode: Optional[str] = Field(default=UNSET, alias="retentionMode")
    """The retention mode for the run. The default value is RETAIN. Amazon Web Services HealthOmics stores a fixed
    number of runs that are available to the console and API. In the default mode (RETAIN), you need to remove runs
    manually when the number of run exceeds the maximum. If you set the retention mode to REMOVE, Amazon Web Services
    HealthOmics automatically removes runs (that have mode set to REMOVE) when the number of run exceeds the maximum.
    All run logs are available in CloudWatch logs, if you need information about a run that is no longer available to
    the API. For more information about re"""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The storage type for the run. If you set the storage type to DYNAMIC, Amazon Web Services HealthOmics dynamically
    scales the storage up or down, based on file system utilization. By default, the run uses STATIC storage type, which
    allocates a fixed amount of storage. For more information about DYNAMIC and STATIC storage, see Run storage types in
    the Amazon Web Services HealthOmics User Guide."""

    workflow_owner_id: Optional[str] = Field(default=UNSET, alias="workflowOwnerId")
    """The 12-digit account ID of the workflow owner that is used for running a shared workflow. The workflow owner ID
    can be retrieved using the GetShare API operation. If you are the workflow owner, you do not need to include this
    ID."""

    workflow_version_name: Optional[str] = Field(default=UNSET, alias="workflowVersionName")
    """The name of the workflow version. Use workflow versions to track and organize changes to the workflow. If your
    workflow has multiple versions, the run uses the default version unless you specify a version name. To learn more,
    see Workflow versioning in the Amazon Web Services HealthOmics User Guide."""

    networking_mode: Optional[str] = Field(default=UNSET, alias="networkingMode")
    """Optional configuration for run networking behavior. If not specified, this will default to RESTRICTED."""

    scratch_storage_mode: Optional[str] = Field(default=UNSET, alias="scratchStorageMode")
    """Optional configuration for enabling scratch ephemeral storage mounted at /tmp. If not specified, this will
    default to SHARED. This configuration is applicable only for CPU tasks. For tasks using GPUs, scratch storage is
    always LOCAL."""

    configuration_name: Optional[str] = Field(default=UNSET, alias="configurationName")
    """Optional configuration name to use for the workflow run."""

    session_policy: Optional[str] = Field(default=UNSET, alias="sessionPolicy")
    """Optional inline policy json for scoping down permissions via a session policy on the IAM role provided in the
    roleArn parameter."""

    engine_settings: Optional[dict[str, Any]] = Field(default=UNSET, alias="engineSettings")
    """Engine-specific settings for the workflow run. Use this field to specify configuration options that are specific
    to the workflow engine (for example, Nextflow profiles)."""

    output_uri_prefix_mode: Optional[str] = Field(default=UNSET, alias="outputUriPrefixMode")
    """You can control the path prefixes that the service adds beneath outputUri. If you don't specify a value, the
    service uses SERVICE_DEFINED, which adds a run-specific prefix."""


class RunRequestDict(TypedDict):
    workflow_id: NotRequired[str]
    workflow_type: NotRequired[str]
    run_id: NotRequired[str]
    role_arn: str
    name: NotRequired[str]
    cache_id: NotRequired[str]
    cache_behavior: NotRequired[str]
    run_group_id: NotRequired[str]
    priority: NotRequired[int]
    parameters: NotRequired[dict[str, Any]]
    storage_capacity: NotRequired[int]
    output_uri: str
    log_level: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    request_id: str
    retention_mode: NotRequired[str]
    storage_type: NotRequired[str]
    workflow_owner_id: NotRequired[str]
    workflow_version_name: NotRequired[str]
    networking_mode: NotRequired[str]
    scratch_storage_mode: NotRequired[str]
    configuration_name: NotRequired[str]
    session_policy: NotRequired[str]
    engine_settings: NotRequired[dict[str, Any]]
    output_uri_prefix_mode: NotRequired[str]
