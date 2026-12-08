from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubmissionSummary(SdkBaseModel):
    successful_start_submission_count: Optional[int] = Field(default=UNSET, alias="successfulStartSubmissionCount")
    """The number of successful start submissions."""

    failed_start_submission_count: Optional[int] = Field(default=UNSET, alias="failedStartSubmissionCount")
    """The number of failed start submissions."""

    pending_start_submission_count: Optional[int] = Field(default=UNSET, alias="pendingStartSubmissionCount")
    """The number of pending start submissions."""

    successful_cancel_submission_count: Optional[int] = Field(default=UNSET, alias="successfulCancelSubmissionCount")
    """The number of successful cancel submissions."""

    failed_cancel_submission_count: Optional[int] = Field(default=UNSET, alias="failedCancelSubmissionCount")
    """The number of failed cancel submissions."""

    successful_delete_submission_count: Optional[int] = Field(default=UNSET, alias="successfulDeleteSubmissionCount")
    """The number of successful delete submissions."""

    failed_delete_submission_count: Optional[int] = Field(default=UNSET, alias="failedDeleteSubmissionCount")
    """The number of failed delete submissions."""


class SubmissionSummaryDict(TypedDict):
    successful_start_submission_count: NotRequired[int]
    failed_start_submission_count: NotRequired[int]
    pending_start_submission_count: NotRequired[int]
    successful_cancel_submission_count: NotRequired[int]
    failed_cancel_submission_count: NotRequired[int]
    successful_delete_submission_count: NotRequired[int]
    failed_delete_submission_count: NotRequired[int]
