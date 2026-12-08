from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_version_list_item import WorkflowVersionListItem, WorkflowVersionListItemDict


class ListWorkflowVersionsResponse(SdkBaseModel):
    items: Optional[list[WorkflowVersionListItem]] = UNSET
    """A list of workflow version items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListWorkflowVersionsResponseDict(TypedDict):
    items: NotRequired[list[WorkflowVersionListItemDict]]
    next_token: NotRequired[str]
