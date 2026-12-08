from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .default_run_setting import DefaultRunSetting, DefaultRunSettingDict
from .run_summary import RunSummary, RunSummaryDict
from .submission_summary import SubmissionSummary, SubmissionSummaryDict


class GetBatchResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier portion of the run batch ARN."""

    arn: Optional[str] = UNSET
    """The unique ARN of the run batch."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) for the run batch."""

    name: Optional[str] = UNSET
    """The optional user-friendly name of the batch."""

    status: Optional[str] = UNSET
    """The current status of the run batch. Possible values: CREATING (initial setup), PENDING (ready to submit runs),
    SUBMITTING (submitting runs), INPROGRESS (runs executing), STOPPING (cancellation in progress), PROCESSED (all runs
    completed), CANCELLED (batch cancelled), FAILED (batch failed), RUNS_DELETING (deleting runs), RUNS_DELETE_FAILED
    (run deletion failed for some or all runs), RUNS_DELETED (runs deleted)."""

    tags: Optional[dict[str, str]] = UNSET
    """Amazon Web Services tags associated with the run batch."""

    total_runs: Optional[int] = Field(default=UNSET, alias="totalRuns")
    """The total number of runs in the batch."""

    default_run_setting: Optional[DefaultRunSetting] = Field(default=UNSET, alias="defaultRunSetting")
    submission_summary: Optional[SubmissionSummary] = Field(default=UNSET, alias="submissionSummary")
    run_summary: Optional[RunSummary] = Field(default=UNSET, alias="runSummary")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the batch was created."""

    submitted_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="submittedTime")
    """The timestamp when all run submissions completed."""

    processed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="processedTime")
    """The timestamp when all run executions completed."""

    failed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="failedTime")
    """The timestamp when the batch transitioned to a FAILED status."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """A description of the batch failure. Present only when status is FAILED."""


class GetBatchResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    uuid: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    total_runs: NotRequired[int]
    default_run_setting: NotRequired[DefaultRunSettingDict]
    submission_summary: NotRequired[SubmissionSummaryDict]
    run_summary: NotRequired[RunSummaryDict]
    creation_time: NotRequired[RFC3339DateTime]
    submitted_time: NotRequired[RFC3339DateTime]
    processed_time: NotRequired[RFC3339DateTime]
    failed_time: NotRequired[RFC3339DateTime]
    failure_reason: NotRequired[str]
