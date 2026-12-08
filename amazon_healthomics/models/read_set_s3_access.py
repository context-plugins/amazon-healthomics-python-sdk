from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadSetS3Access(SdkBaseModel):
    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """The S3 URI for each read set file."""


class ReadSetS3AccessDict(TypedDict):
    s3_uri: NotRequired[str]
