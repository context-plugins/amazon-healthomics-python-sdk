from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RunCacheListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the run cache."""

    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """Default cache behavior for the run cache."""

    cache_s3_uri: Optional[str] = Field(default=UNSET, alias="cacheS3Uri")
    """The S3 uri for the run cache data."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The time that this run cache was created (an ISO 8601 formatted string)."""

    id: Optional[str] = UNSET
    """The identifier for this run cache."""

    name: Optional[str] = UNSET
    """The name of the run cache."""

    status: Optional[str] = UNSET
    """The run cache status."""


class RunCacheListItemDict(TypedDict):
    arn: NotRequired[str]
    cache_behavior: NotRequired[str]
    cache_s3_uri: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
