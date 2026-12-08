from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequenceStoreS3Access(SdkBaseModel):
    s3_uri: Optional[str] = Field(default=UNSET, alias="s3Uri")
    """The S3 URI of the sequence store."""

    s3_access_point_arn: Optional[str] = Field(default=UNSET, alias="s3AccessPointArn")
    """This is ARN of the access point associated with the S3 bucket storing read sets."""

    access_log_location: Optional[str] = Field(default=UNSET, alias="accessLogLocation")
    """Location of the access logs."""


class SequenceStoreS3AccessDict(TypedDict):
    s3_uri: NotRequired[str]
    s3_access_point_arn: NotRequired[str]
    access_log_location: NotRequired[str]
