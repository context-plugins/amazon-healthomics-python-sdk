from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_access_config import S3AccessConfig, S3AccessConfigDict


class SequencestoreRequestUpdateSequenceStore(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name for the sequence store."""

    description: Optional[str] = UNSET
    """A description for the sequence store."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """To ensure that requests don't run multiple times, specify a unique token for each request."""

    fallback_location: Optional[str] = Field(default=UNSET, alias="fallbackLocation")
    """The S3 URI of a bucket and folder to store Read Sets that fail to upload."""

    propagated_set_level_tags: Optional[list[str]] = Field(default=UNSET, alias="propagatedSetLevelTags")
    """The tags keys to propagate to the S3 objects associated with read sets in the sequence store."""

    s3_access_config: Optional[S3AccessConfig] = Field(default=UNSET, alias="s3AccessConfig")


class SequencestoreRequestUpdateSequenceStoreDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    fallback_location: NotRequired[str]
    propagated_set_level_tags: NotRequired[list[str]]
    s3_access_config: NotRequired[S3AccessConfigDict]
