from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .image_details import ImageDetails, ImageDetailsDict


class GetRunTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The task's ID."""

    status: Optional[str] = UNSET
    """The task's status."""

    name: Optional[str] = UNSET
    """The task's name."""

    cpus: Optional[int] = UNSET
    """The task's CPU usage."""

    cache_hit: Optional[bool] = Field(default=UNSET, alias="cacheHit")
    """Set to true if Amazon Web Services HealthOmics found a matching entry in the run cache for this task."""

    cache_s3_uri: Optional[str] = Field(default=UNSET, alias="cacheS3Uri")
    """The S3 URI of the cache location."""

    memory: Optional[int] = UNSET
    """The task's memory use in gigabytes."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the task was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The task's start time."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stopTime")
    """The task's stop time."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The task's status message."""

    log_stream: Optional[str] = Field(default=UNSET, alias="logStream")
    """The task's log stream."""

    gpus: Optional[int] = UNSET
    """The number of Graphics Processing Units (GPU) specified in the task."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The instance type for a task."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason a task has failed."""

    image_details: Optional[ImageDetails] = Field(default=UNSET, alias="imageDetails")
    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) for the workflow task."""


class GetRunTaskResponseDict(TypedDict):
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
    status_message: NotRequired[str]
    log_stream: NotRequired[str]
    gpus: NotRequired[int]
    instance_type: NotRequired[str]
    failure_reason: NotRequired[str]
    image_details: NotRequired[ImageDetailsDict]
    uuid: NotRequired[str]
