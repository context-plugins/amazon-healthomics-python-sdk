from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAnnotationImportResponse(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The job's ID."""


class StartAnnotationImportResponseDict(TypedDict):
    job_id: str
