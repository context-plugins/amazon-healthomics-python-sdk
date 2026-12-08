from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_read_set_filter import ImportReadSetFilter, ImportReadSetFilterDict


class SequencestoreImportjobsRequest(SdkBaseModel):
    filter: Optional[ImportReadSetFilter] = UNSET


class SequencestoreImportjobsRequestDict(TypedDict):
    filter: NotRequired[ImportReadSetFilterDict]
