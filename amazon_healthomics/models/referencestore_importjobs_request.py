from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_reference_filter import ImportReferenceFilter, ImportReferenceFilterDict


class ReferencestoreImportjobsRequest(SdkBaseModel):
    filter: Optional[ImportReferenceFilter] = UNSET


class ReferencestoreImportjobsRequestDict(TypedDict):
    filter: NotRequired[ImportReferenceFilterDict]
