from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_read_set_activation_job_source_item import (
    StartReadSetActivationJobSourceItem,
    StartReadSetActivationJobSourceItemDict,
)


class SequencestoreActivationjobRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """To ensure that jobs don't run multiple times, specify a unique token for each job."""

    sources: list[StartReadSetActivationJobSourceItem]
    """The job's source files."""


class SequencestoreActivationjobRequestDict(TypedDict):
    client_token: NotRequired[str]
    sources: list[StartReadSetActivationJobSourceItemDict]
