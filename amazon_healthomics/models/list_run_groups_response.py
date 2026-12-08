from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run_group_list_item import RunGroupListItem, RunGroupListItemDict


class ListRunGroupsResponse(SdkBaseModel):
    items: Optional[list[RunGroupListItem]] = UNSET
    """A list of groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListRunGroupsResponseDict(TypedDict):
    items: NotRequired[list[RunGroupListItemDict]]
    next_token: NotRequired[str]
