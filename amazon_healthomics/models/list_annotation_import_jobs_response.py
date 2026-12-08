from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .annotation_import_job_item import AnnotationImportJobItem, AnnotationImportJobItemDict


class ListAnnotationImportJobsResponse(SdkBaseModel):
    annotation_import_jobs: Optional[list[AnnotationImportJobItem]] = Field(default=UNSET, alias="annotationImportJobs")
    """A list of jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specifies the pagination token from a previous request to retrieve the next page of results."""


class ListAnnotationImportJobsResponseDict(TypedDict):
    annotation_import_jobs: NotRequired[list[AnnotationImportJobItemDict]]
    next_token: NotRequired[str]
