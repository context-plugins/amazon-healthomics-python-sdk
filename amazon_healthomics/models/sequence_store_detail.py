from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sse_config import SseConfig, SseConfigDict


class SequenceStoreDetail(SdkBaseModel):
    arn: str
    """The store's ARN."""

    id: str
    """The store's ID."""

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
    """Status of the sequence store."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The status message of the sequence store."""

    update_time: Optional[str] = Field(default=UNSET, alias="updateTime")
    """The last-updated time of the Sequence Store."""


class SequenceStoreDetailDict(TypedDict):
    arn: str
    id: str
    name: NotRequired[str]
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    creation_time: str
    fallback_location: NotRequired[str]
    e_tag_algorithm_family: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    update_time: NotRequired[str]
