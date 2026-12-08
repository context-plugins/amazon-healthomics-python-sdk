from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunGroupRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name for the group."""

    max_cpus: Optional[int] = Field(default=UNSET, alias="maxCpus")
    """The maximum number of CPUs that can run concurrently across all active runs in the run group."""

    max_runs: Optional[int] = Field(default=UNSET, alias="maxRuns")
    """The maximum number of runs that can be running at the same time."""

    max_duration: Optional[int] = Field(default=UNSET, alias="maxDuration")
    """The maximum time for each run (in minutes). If a run exceeds the maximum run time, the run fails
    automatically."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the group."""

    request_id: str = Field(alias="requestId")
    """To ensure that requests don't run multiple times, specify a unique ID for each request."""

    max_gpus: Optional[int] = Field(default=UNSET, alias="maxGpus")
    """The maximum number of GPUs that can run concurrently across all active runs in the run group."""


class RunGroupRequestDict(TypedDict):
    name: NotRequired[str]
    max_cpus: NotRequired[int]
    max_runs: NotRequired[int]
    max_duration: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    request_id: str
    max_gpus: NotRequired[int]
