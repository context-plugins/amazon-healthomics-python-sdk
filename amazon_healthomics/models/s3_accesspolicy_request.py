from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3AccesspolicyRequest(SdkBaseModel):
    s3_access_policy: str = Field(alias="s3AccessPolicy")
    """The resource policy that controls S3 access to the store."""


class S3AccesspolicyRequestDict(TypedDict):
    s3_access_policy: str
