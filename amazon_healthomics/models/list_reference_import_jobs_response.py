from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_reference_job_item import ImportReferenceJobItem, ImportReferenceJobItemDict


class ListReferenceImportJobsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    import_jobs: Optional[list[ImportReferenceJobItem]] = Field(default=UNSET, alias="importJobs")
    """A lis of jobs."""


class ListReferenceImportJobsResponseDict(TypedDict):
    next_token: NotRequired[str]
    import_jobs: NotRequired[list[ImportReferenceJobItemDict]]
