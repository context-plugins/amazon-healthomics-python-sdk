from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class BatchListItem(SdkBaseModel):
    id: Optional[str] = UNSET
    """The batch identifier."""

    name: Optional[str] = UNSET
    """The batch name."""

    status: Optional[str] = UNSET
    """The current batch status."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the batch was created."""

    total_runs: Optional[int] = Field(default=UNSET, alias="totalRuns")
    """The total number of runs in the batch."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The identifier of the workflow used for the batch."""


class BatchListItemDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    total_runs: NotRequired[int]
    workflow_id: NotRequired[str]
