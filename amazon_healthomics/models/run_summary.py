from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunSummary(SdkBaseModel):
    pending_run_count: Optional[int] = Field(default=UNSET, alias="pendingRunCount")
    """The number of pending runs."""

    starting_run_count: Optional[int] = Field(default=UNSET, alias="startingRunCount")
    """The number of starting runs."""

    running_run_count: Optional[int] = Field(default=UNSET, alias="runningRunCount")
    """The number of running runs."""

    stopping_run_count: Optional[int] = Field(default=UNSET, alias="stoppingRunCount")
    """The number of stopping runs."""

    completed_run_count: Optional[int] = Field(default=UNSET, alias="completedRunCount")
    """The number of completed runs."""

    deleted_run_count: Optional[int] = Field(default=UNSET, alias="deletedRunCount")
    """The number of deleted runs."""

    failed_run_count: Optional[int] = Field(default=UNSET, alias="failedRunCount")
    """The number of failed runs."""

    cancelled_run_count: Optional[int] = Field(default=UNSET, alias="cancelledRunCount")
    """The number of cancelled runs."""


class RunSummaryDict(TypedDict):
    pending_run_count: NotRequired[int]
    starting_run_count: NotRequired[int]
    running_run_count: NotRequired[int]
    stopping_run_count: NotRequired[int]
    completed_run_count: NotRequired[int]
    deleted_run_count: NotRequired[int]
    failed_run_count: NotRequired[int]
    cancelled_run_count: NotRequired[int]
