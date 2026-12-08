from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CompleteMultipartReadSetUploadResponse(SdkBaseModel):
    read_set_id: str = Field(alias="readSetId")
    """The read set ID created for an uploaded read set."""


class CompleteMultipartReadSetUploadResponseDict(TypedDict):
    read_set_id: str
