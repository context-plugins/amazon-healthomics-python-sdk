from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_read_set_import_job_source_item import StartReadSetImportJobSourceItem, StartReadSetImportJobSourceItemDict


class SequencestoreImportjobRequest(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """A service role for the job."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """To ensure that jobs don't run multiple times, specify a unique token for each job."""

    sources: list[StartReadSetImportJobSourceItem]
    """The job's source files."""


class SequencestoreImportjobRequestDict(TypedDict):
    role_arn: str
    client_token: NotRequired[str]
    sources: list[StartReadSetImportJobSourceItemDict]
