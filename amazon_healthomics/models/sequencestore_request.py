from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_access_config import S3AccessConfig, S3AccessConfigDict
from .sse_config import SseConfig, SseConfigDict


class SequencestoreRequest(SdkBaseModel):
    name: str
    """A name for the store."""

    description: Optional[str] = UNSET
    """A description for the store."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    tags: Optional[dict[str, str]] = UNSET
    """Tags for the store. You can configure up to 50 tags."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """An idempotency token used to dedupe retry requests so that duplicate runs are not created."""

    fallback_location: Optional[str] = Field(default=UNSET, alias="fallbackLocation")
    """An S3 location that is used to store files that have failed a direct upload. You can add or change the
    fallbackLocation after creating a sequence store. This is not required if you are uploading files from a different
    S3 bucket."""

    e_tag_algorithm_family: Optional[str] = Field(default=UNSET, alias="eTagAlgorithmFamily")
    """The ETag algorithm family to use for ingested read sets. The default value is MD5up. For more information on
    ETags, see ETags and data provenance in the Amazon Web Services HealthOmics User Guide."""

    propagated_set_level_tags: Optional[list[str]] = Field(default=UNSET, alias="propagatedSetLevelTags")
    """The tags keys to propagate to the S3 objects associated with read sets in the sequence store. These tags can be
    used as input to add metadata to your read sets."""

    s3_access_config: Optional[S3AccessConfig] = Field(default=UNSET, alias="s3AccessConfig")


class SequencestoreRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    fallback_location: NotRequired[str]
    e_tag_algorithm_family: NotRequired[str]
    propagated_set_level_tags: NotRequired[list[str]]
    s3_access_config: NotRequired[S3AccessConfigDict]
