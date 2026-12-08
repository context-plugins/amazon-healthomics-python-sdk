from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_list_item import WorkflowListItem, WorkflowListItemDict


class ListWorkflowsResponse(SdkBaseModel):
    items: Optional[list[WorkflowListItem]] = UNSET
    """A list of workflow items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListWorkflowsResponseDict(TypedDict):
    items: NotRequired[list[WorkflowListItemDict]]
    next_token: NotRequired[str]
