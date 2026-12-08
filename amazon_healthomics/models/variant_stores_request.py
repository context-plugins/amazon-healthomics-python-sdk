from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_variant_stores_filter import ListVariantStoresFilter, ListVariantStoresFilterDict


class VariantStoresRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """A list of store IDs."""

    filter: Optional[ListVariantStoresFilter] = UNSET


class VariantStoresRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    filter: NotRequired[ListVariantStoresFilterDict]
