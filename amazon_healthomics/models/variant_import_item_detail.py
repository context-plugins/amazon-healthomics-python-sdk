from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VariantImportItemDetail(SdkBaseModel):
    source: str
    """The source file's location in Amazon S3."""

    job_status: str = Field(alias="jobStatus")
    """The item's job status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message that provides additional context about a job"""


class VariantImportItemDetailDict(TypedDict):
    source: str
    job_status: str
    status_message: NotRequired[str]
