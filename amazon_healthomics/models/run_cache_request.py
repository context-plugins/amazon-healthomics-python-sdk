from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunCacheRequest(SdkBaseModel):
    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """Default cache behavior for runs that use this cache. Supported values are: CACHE_ON_FAILURE: Caches task outputs
    from completed tasks for runs that fail. This setting is useful if you're debugging a workflow that fails after
    several tasks completed successfully. The subsequent run uses the cache outputs for previously-completed tasks if
    the task definition, inputs, and container in ECR are identical to the prior run. CACHE_ALWAYS: Caches task outputs
    from completed tasks for all runs. This setting is useful in development mode, but do not use it in a production
    setting. If you don't specify a"""

    cache_s3_location: str = Field(alias="cacheS3Location")
    """Specify the S3 location for storing the cached task outputs. This data must be immediately accessible (not in an
    archived state)."""

    description: Optional[str] = UNSET
    """Enter a description of the run cache."""

    name: Optional[str] = UNSET
    """Enter a user-friendly name for the run cache."""

    request_id: str = Field(alias="requestId")
    """A unique request token, to ensure idempotency. If you don't specify a token, Amazon Web Services HealthOmics
    automatically generates a universally unique identifier (UUID) for the request."""

    tags: Optional[dict[str, str]] = UNSET
    """Specify one or more tags to associate with this run cache."""

    cache_bucket_owner_id: Optional[str] = Field(default=UNSET, alias="cacheBucketOwnerId")
    """The Amazon Web Services account ID of the expected owner of the S3 bucket for the run cache. If not provided,
    your account ID is set as the owner of the bucket."""


class RunCacheRequestDict(TypedDict):
    cache_behavior: NotRequired[str]
    cache_s3_location: str
    description: NotRequired[str]
    name: NotRequired[str]
    request_id: str
    tags: NotRequired[dict[str, str]]
    cache_bucket_owner_id: NotRequired[str]
