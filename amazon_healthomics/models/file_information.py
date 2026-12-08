from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_s3_access import ReadSetS3Access, ReadSetS3AccessDict


class FileInformation(SdkBaseModel):
    total_parts: Optional[int] = Field(default=UNSET, alias="totalParts")
    """The file's total parts."""

    part_size: Optional[int] = Field(default=UNSET, alias="partSize")
    """The file's part size."""

    content_length: Optional[int] = Field(default=UNSET, alias="contentLength")
    """The file's content length."""

    s3_access: Optional[ReadSetS3Access] = Field(default=UNSET, alias="s3Access")


class FileInformationDict(TypedDict):
    total_parts: NotRequired[int]
    part_size: NotRequired[int]
    content_length: NotRequired[int]
    s3_access: NotRequired[ReadSetS3AccessDict]
