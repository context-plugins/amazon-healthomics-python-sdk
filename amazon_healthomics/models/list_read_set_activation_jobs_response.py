from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activate_read_set_job_item import ActivateReadSetJobItem, ActivateReadSetJobItemDict


class ListReadSetActivationJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    activation_jobs: Optional[list[ActivateReadSetJobItem]] = Field(default=UNSET, alias="activationJobs")
    """A list of jobs."""


class ListReadSetActivationJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    activation_jobs: NotRequired[list[ActivateReadSetJobItemDict]]
