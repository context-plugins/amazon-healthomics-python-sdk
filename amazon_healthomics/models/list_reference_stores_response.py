from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_store_detail import ReferenceStoreDetail, ReferenceStoreDetailDict


class ListReferenceStoresResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    reference_stores: list[ReferenceStoreDetail] = Field(alias="referenceStores")
    """A list of reference stores."""


class ListReferenceStoresResponseDict(TypedDict):
    next_token: NotRequired[str]
    reference_stores: list[ReferenceStoreDetailDict]
