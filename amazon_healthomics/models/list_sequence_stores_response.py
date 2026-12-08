from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_store_detail import SequenceStoreDetail, SequenceStoreDetailDict


class ListSequenceStoresResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    sequence_stores: list[SequenceStoreDetail] = Field(alias="sequenceStores")
    """A list of sequence stores."""


class ListSequenceStoresResponseDict(TypedDict):
    next_token: NotRequired[str]
    sequence_stores: list[SequenceStoreDetailDict]
