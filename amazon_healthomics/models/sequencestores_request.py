from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_store_filter import SequenceStoreFilter, SequenceStoreFilterDict


class SequencestoresRequest(SdkBaseModel):
    filter: Optional[SequenceStoreFilter] = UNSET


class SequencestoresRequestDict(TypedDict):
    filter: NotRequired[SequenceStoreFilterDict]
