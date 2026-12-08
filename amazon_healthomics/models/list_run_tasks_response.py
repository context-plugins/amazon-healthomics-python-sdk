from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_list_item import TaskListItem, TaskListItemDict


class ListRunTasksResponse(SdkBaseModel):
    items: Optional[list[TaskListItem]] = UNSET
    """A list of tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListRunTasksResponseDict(TypedDict):
    items: NotRequired[list[TaskListItemDict]]
    next_token: NotRequired[str]
