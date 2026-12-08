from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetRunCacheResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the run cache."""

    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """The default cache behavior for runs using this cache."""

    cache_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="cacheBucketOwnerId")
    """The identifier of the bucket owner."""

    cache_s3_uri: Optional[str] = Field(default=UNSET, alias="cacheS3Uri")
    """The S3 URI where the cache data is stored."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Creation time of the run cache (an ISO 8601 formatted string)."""

    description: Optional[str] = UNSET
    """The run cache description."""

    id: Optional[str] = UNSET
    """The run cache ID."""

    name: Optional[str] = UNSET
    """The run cache name."""

    status: Optional[str] = UNSET
    """The run cache status."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the run cache."""


class GetRunCacheResponseDict(TypedDict):
    arn: NotRequired[str]
    cache_behavior: NotRequired[str]
    cache_bucket_owner_id: NotRequired[str]
    cache_s3_uri: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
