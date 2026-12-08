from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_read_set import ExportReadSet, ExportReadSetDict


class SequencestoreExportjobRequest(SdkBaseModel):
    destination: str
    """A location for exported files in Amazon S3."""

    role_arn: str = Field(alias="roleArn")
    """A service role for the job."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """To ensure that jobs don't run multiple times, specify a unique token for each job."""

    sources: list[ExportReadSet]
    """The job's source files."""


class SequencestoreExportjobRequestDict(TypedDict):
    destination: str
    role_arn: str
    client_token: NotRequired[str]
    sources: list[ExportReadSetDict]
