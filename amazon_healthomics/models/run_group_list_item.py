from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RunGroupListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The group's ARN."""

    id: Optional[str] = UNSET
    """The group's ID."""

    name: Optional[str] = UNSET
    """The group's name."""

    max_cpus: Optional[int] = Field(default=UNSET, alias="maxCpus")
    """The group's maximum CPU count setting."""

    max_runs: Optional[int] = Field(default=UNSET, alias="maxRuns")
    """The group's maximum concurrent run setting."""

    max_duration: Optional[int] = Field(default=UNSET, alias="maxDuration")
    """The group's maximum duration setting in minutes."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the group was created."""

    max_gpus: Optional[int] = Field(default=UNSET, alias="maxGpus")
    """The maximum GPUs that can be used by a run group."""


class RunGroupListItemDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    max_cpus: NotRequired[int]
    max_runs: NotRequired[int]
    max_duration: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    max_gpus: NotRequired[int]
