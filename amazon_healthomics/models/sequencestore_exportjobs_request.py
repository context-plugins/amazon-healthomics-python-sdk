from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_read_set_filter import ExportReadSetFilter, ExportReadSetFilterDict


class SequencestoreExportjobsRequest(SdkBaseModel):
    filter: Optional[ExportReadSetFilter] = UNSET


class SequencestoreExportjobsRequestDict(TypedDict):
    filter: NotRequired[ExportReadSetFilterDict]
