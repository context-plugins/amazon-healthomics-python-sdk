from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run_batch_list_item import RunBatchListItem, RunBatchListItemDict


class ListRunsInBatchResponse(SdkBaseModel):
    runs: Optional[list[RunBatchListItem]] = UNSET
    """A list of run entries in the batch. See RunBatchListItem."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to retrieve the next page of results. Absent when the last run has been returned."""


class ListRunsInBatchResponseDict(TypedDict):
    runs: NotRequired[list[RunBatchListItemDict]]
    next_token: NotRequired[str]
