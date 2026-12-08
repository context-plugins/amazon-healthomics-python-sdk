from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .variant_store_item import VariantStoreItem, VariantStoreItemDict


class ListVariantStoresResponse(SdkBaseModel):
    variant_stores: Optional[list[VariantStoreItem]] = Field(default=UNSET, alias="variantStores")
    """A list of variant stores."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListVariantStoresResponseDict(TypedDict):
    variant_stores: NotRequired[list[VariantStoreItemDict]]
    next_token: NotRequired[str]
