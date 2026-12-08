from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run_list_item import RunListItem, RunListItemDict


class ListRunsResponse(SdkBaseModel):
    items: Optional[list[RunListItem]] = UNSET
    """A list of runs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListRunsResponseDict(TypedDict):
    items: NotRequired[list[RunListItemDict]]
    next_token: NotRequired[str]
