from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_filter import ReferenceFilter, ReferenceFilterDict


class ReferencestoreReferencesRequest(SdkBaseModel):
    filter: Optional[ReferenceFilter] = UNSET


class ReferencestoreReferencesRequestDict(TypedDict):
    filter: NotRequired[ReferenceFilterDict]
