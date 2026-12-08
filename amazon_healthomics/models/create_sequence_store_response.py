from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_store_s3_access import SequenceStoreS3Access, SequenceStoreS3AccessDict
from .sse_config import SseConfig, SseConfigDict


class CreateSequenceStoreResponse(SdkBaseModel):
    id: str
    """The store's ID."""

    arn: str
    """The store's ARN."""

    name: Optional[str] = UNSET
    """The store's name."""

    description: Optional[str] = UNSET
    """The store's description."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    creation_time: str = Field(alias="creationTime")
    """When the store was created."""

    fallback_location: Optional[str] = Field(default=UNSET, alias="fallbackLocation")
    """An S3 location that is used to store files that have failed a direct upload."""

    e_tag_algorithm_family: Optional[str] = Field(default=UNSET, alias="eTagAlgorithmFamily")
    """The algorithm family of the ETag."""

    status: Optional[str] = UNSET
    """The status of the sequence store."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status message of the sequence store."""

    propagated_set_level_tags: Optional[list[str]] = Field(default=UNSET, alias="propagatedSetLevelTags")
    """The tags keys to propagate to the S3 objects associated with read sets in the sequence store."""

    s3_access: Optional[SequenceStoreS3Access] = Field(default=UNSET, alias="s3Access")


class CreateSequenceStoreResponseDict(TypedDict):
    id: str
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    creation_time: str
    fallback_location: NotRequired[str]
    e_tag_algorithm_family: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    propagated_set_level_tags: NotRequired[list[str]]
    s3_access: NotRequired[SequenceStoreS3AccessDict]
