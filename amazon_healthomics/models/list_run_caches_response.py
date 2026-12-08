from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run_cache_list_item import RunCacheListItem, RunCacheListItemDict


class ListRunCachesResponse(SdkBaseModel):
    items: Optional[list[RunCacheListItem]] = UNSET
    """Details about each run cache in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token to retrieve additional run caches. If the response does not have a nextTokenvalue, you have
    reached to the end of the list."""


class ListRunCachesResponseDict(TypedDict):
    items: NotRequired[list[RunCacheListItemDict]]
    next_token: NotRequired[str]
