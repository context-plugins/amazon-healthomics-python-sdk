from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_annotation_import_jobs_filter import ListAnnotationImportJobsFilter, ListAnnotationImportJobsFilterDict


class ImportAnnotationsRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """IDs of annotation import jobs to retrieve."""

    filter: Optional[ListAnnotationImportJobsFilter] = UNSET


class ImportAnnotationsRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    filter: NotRequired[ListAnnotationImportJobsFilterDict]
