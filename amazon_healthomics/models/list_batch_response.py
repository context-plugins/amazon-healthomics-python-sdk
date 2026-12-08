from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_list_item import BatchListItem, BatchListItemDict


class ListBatchResponse(SdkBaseModel):
    items: Optional[list[BatchListItem]] = UNSET
    """A list of batch summary objects. See BatchListItem."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to retrieve the next page of results. Absent when no further results are available."""


class ListBatchResponseDict(TypedDict):
    items: NotRequired[list[BatchListItemDict]]
    next_token: NotRequired[str]
