from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3AccessConfig(SdkBaseModel):
    access_log_location: Optional[str] = Field(default=UNSET, alias="accessLogLocation")
    """Location of the access logs."""


class S3AccessConfigDict(TypedDict):
    access_log_location: NotRequired[str]
