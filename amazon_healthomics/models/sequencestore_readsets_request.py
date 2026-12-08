from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_filter import ReadSetFilter, ReadSetFilterDict


class SequencestoreReadsetsRequest(SdkBaseModel):
    filter: Optional[ReadSetFilter] = UNSET


class SequencestoreReadsetsRequestDict(TypedDict):
    filter: NotRequired[ReadSetFilterDict]
