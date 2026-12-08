from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_list_item import ReadSetListItem, ReadSetListItemDict


class ListReadSetsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""

    read_sets: list[ReadSetListItem] = Field(alias="readSets")
    """A list of read sets."""


class ListReadSetsResponseDict(TypedDict):
    next_token: NotRequired[str]
    read_sets: list[ReadSetListItemDict]
