from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RunListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The run's ARN."""

    id: Optional[str] = UNSET
    """The run's ID."""

    status: Optional[str] = UNSET
    """The run's status."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The run's workflow ID."""

    batch_id: Optional[str] = Field(default=UNSET, alias="batchId")
    """The run's batch ID."""

    name: Optional[str] = UNSET
    """The run's name."""

    priority: Optional[int] = UNSET
    """The run's priority."""

    storage_capacity: Optional[int] = Field(default=UNSET, alias="storageCapacity")
    """The run's storage capacity in gibibytes. For dynamic storage, after the run has completed, this value is the
    maximum amount of storage used during the run."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the run was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """When the run started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stopTime")
    """When the run stopped."""

    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The run's storage type."""

    workflow_version_name: Optional[str] = Field(default=UNSET, alias="workflowVersionName")
    """The name of the workflow version."""

    workflow_name: Optional[str] = Field(default=UNSET, alias="workflowName")
    """The name of the workflow."""


class RunListItemDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[str]
    workflow_id: NotRequired[str]
    batch_id: NotRequired[str]
    name: NotRequired[str]
    priority: NotRequired[int]
    storage_capacity: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
    storage_type: NotRequired[str]
    workflow_version_name: NotRequired[str]
    workflow_name: NotRequired[str]
