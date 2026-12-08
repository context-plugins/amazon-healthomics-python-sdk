from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_variant_import_jobs_filter import ListVariantImportJobsFilter, ListVariantImportJobsFilterDict


class ImportVariantsRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of job IDs."""

    filter: Optional[ListVariantImportJobsFilter] = UNSET


class ImportVariantsRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    filter: NotRequired[ListVariantImportJobsFilterDict]
