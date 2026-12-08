from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .variant_import_job_item import VariantImportJobItem, VariantImportJobItemDict


class ListVariantImportJobsResponse(SdkBaseModel):
    variant_import_jobs: Optional[list[VariantImportJobItem]] = Field(default=UNSET, alias="variantImportJobs")
    """A list of jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListVariantImportJobsResponseDict(TypedDict):
    variant_import_jobs: NotRequired[list[VariantImportJobItemDict]]
    next_token: NotRequired[str]
