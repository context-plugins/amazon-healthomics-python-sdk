from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunBatchListItem(SdkBaseModel):
    run_setting_id: Optional[str] = Field(default=UNSET, alias="runSettingId")
    """The customer-provided identifier for the run configuration. Use this to correlate results back to the input
    configuration provided in inlineSettings or s3UriSettings."""

    run_id: Optional[str] = Field(default=UNSET, alias="runId")
    """The HealthOmics-generated identifier for the workflow run. Empty if submission failed."""

    run_internal_uuid: Optional[str] = Field(default=UNSET, alias="runInternalUuid")
    """The universally unique identifier (UUID) for the run."""

    run_arn: Optional[str] = Field(default=UNSET, alias="runArn")
    """The unique ARN of the workflow run."""

    submission_status: Optional[str] = Field(default=UNSET, alias="submissionStatus")
    """The submission outcome for this run."""

    submission_failure_reason: Optional[str] = Field(default=UNSET, alias="submissionFailureReason")
    """The error category for a failed submission. See the run-level failure table in the HealthOmics User Guide for
    details on each value."""

    submission_failure_message: Optional[str] = Field(default=UNSET, alias="submissionFailureMessage")
    """A detailed message describing the submission failure."""


class RunBatchListItemDict(TypedDict):
    run_setting_id: NotRequired[str]
    run_id: NotRequired[str]
    run_internal_uuid: NotRequired[str]
    run_arn: NotRequired[str]
    submission_status: NotRequired[str]
    submission_failure_reason: NotRequired[str]
    submission_failure_message: NotRequired[str]
