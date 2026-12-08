from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_read_set_job_detail import ExportReadSetJobDetail, ExportReadSetJobDetailDict


class ListReadSetExportJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    export_jobs: Optional[list[ExportReadSetJobDetail]] = Field(default=UNSET, alias="exportJobs")
    """A list of jobs."""


class ListReadSetExportJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    export_jobs: NotRequired[list[ExportReadSetJobDetailDict]]
