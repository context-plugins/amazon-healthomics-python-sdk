from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_store_filter import ReferenceStoreFilter, ReferenceStoreFilterDict


class ReferencestoresRequest(SdkBaseModel):
    filter: Optional[ReferenceStoreFilter] = UNSET


class ReferencestoresRequestDict(TypedDict):
    filter: NotRequired[ReferenceStoreFilterDict]
