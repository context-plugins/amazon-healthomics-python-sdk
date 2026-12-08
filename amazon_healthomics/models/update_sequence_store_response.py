from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sequence_store_s3_access import SequenceStoreS3Access, SequenceStoreS3AccessDict
from .sse_config import SseConfig, SseConfigDict


class UpdateSequenceStoreResponse(SdkBaseModel):
    id: str
    """The ID of the sequence store."""

    arn: str
    """The ARN of the sequence store."""

    name: Optional[str] = UNSET
    """The name of the sequence store."""

    description: Optional[str] = UNSET
    """Description of the sequence store."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    creation_time: str = Field(alias="creationTime")
    """The time when the store was created."""

    update_time: Optional[str] = Field(default=UNSET, alias="updateTime")
    """The last-updated time of the Sequence Store."""

    propagated_set_level_tags: Optional[list[str]] = Field(default=UNSET, alias="propagatedSetLevelTags")
    """The tags keys to propagate to the S3 objects associated with read sets in the sequence store."""

    status: Optional[str] = UNSET
    """The status of the sequence store."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status message of the sequence store."""

    fallback_location: Optional[str] = Field(default=UNSET, alias="fallbackLocation")
    """The S3 URI of a bucket and folder to store Read Sets that fail to upload."""

    s3_access: Optional[SequenceStoreS3Access] = Field(default=UNSET, alias="s3Access")
    e_tag_algorithm_family: Optional[str] = Field(default=UNSET, alias="eTagAlgorithmFamily")
    """The ETag algorithm family to use on ingested read sets."""


class UpdateSequenceStoreResponseDict(TypedDict):
    id: str
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    creation_time: str
    update_time: NotRequired[str]
    propagated_set_level_tags: NotRequired[list[str]]
    status: NotRequired[str]
    status_message: NotRequired[str]
    fallback_location: NotRequired[str]
    s3_access: NotRequired[SequenceStoreS3AccessDict]
    e_tag_algorithm_family: NotRequired[str]
