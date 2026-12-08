from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunGroupRequestUpdateRunGroup(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name for the group."""

    max_cpus: Optional[int] = Field(default=UNSET, alias="maxCpus")
    """The maximum number of CPUs to use."""

    max_runs: Optional[int] = Field(default=UNSET, alias="maxRuns")
    """The maximum number of concurrent runs for the group."""

    max_duration: Optional[int] = Field(default=UNSET, alias="maxDuration")
    """A maximum run time for the group in minutes."""

    max_gpus: Optional[int] = Field(default=UNSET, alias="maxGpus")
    """The maximum GPUs that can be used by a run group."""


class RunGroupRequestUpdateRunGroupDict(TypedDict):
    name: NotRequired[str]
    max_cpus: NotRequired[int]
    max_runs: NotRequired[int]
    max_duration: NotRequired[int]
    max_gpus: NotRequired[int]
