from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_read_set_job_item import ImportReadSetJobItem, ImportReadSetJobItemDict


class ListReadSetImportJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    import_jobs: Optional[list[ImportReadSetJobItem]] = Field(default=UNSET, alias="importJobs")
    """A list of jobs."""


class ListReadSetImportJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    import_jobs: NotRequired[list[ImportReadSetJobItemDict]]
