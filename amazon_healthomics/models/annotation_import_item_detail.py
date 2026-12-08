from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnnotationImportItemDetail(SdkBaseModel):
    source: str
    """The source file's location in Amazon S3."""

    job_status: str = Field(alias="jobStatus")
    """The item's job status."""


class AnnotationImportItemDetailDict(TypedDict):
    source: str
    job_status: str
