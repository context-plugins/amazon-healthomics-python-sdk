from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TaskListItem(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task's ID."""

    status: Optional[str] = UNSET
    """The task's status."""

    name: Optional[str] = UNSET
    """The task's name."""

    cpus: Optional[int] = UNSET
    """The task's CPU count."""

    cache_hit: Optional[bool] = Field(default=UNSET, alias="cacheHit")
    """Set to true if Amazon Web Services HealthOmics found a matching entry in the run cache for this task."""

    cache_s3_uri: Optional[str] = Field(default=UNSET, alias="cacheS3Uri")
    """The S3 URI of the cache location."""

    memory: Optional[int] = UNSET
    """The task's memory use in gigabyes."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the task was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """When the task started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stopTime")
    """When the task stopped."""

    gpus: Optional[int] = UNSET
    """The number of Graphics Processing Units (GPU) specified for the task."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type for a task."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) for the workflow task."""


class TaskListItemDict(TypedDict):
    task_id: NotRequired[str]
    status: NotRequired[str]
    name: NotRequired[str]
    cpus: NotRequired[int]
    cache_hit: NotRequired[bool]
    cache_s3_uri: NotRequired[str]
    memory: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
    gpus: NotRequired[int]
    instance_type: NotRequired[str]
    uuid: NotRequired[str]
