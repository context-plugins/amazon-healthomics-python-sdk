from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadSetUploadPartListItem(SdkBaseModel):
    part_number: int = Field(alias="partNumber")
    """The number identifying the part in an upload."""

    part_size: int = Field(alias="partSize")
    """The size of the the part in an upload."""

    part_source: str = Field(alias="partSource")
    """The origin of the part being direct uploaded."""

    checksum: str
    """A unique identifier used to confirm that parts are being added to the correct upload."""

    creation_time: Optional[str] = Field(default=UNSET, alias="creationTime")
    """The time stamp for when a direct upload was created."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """The time stamp for the most recent update to an uploaded part."""


class ReadSetUploadPartListItemDict(TypedDict):
    part_number: int
    part_size: int
    part_source: str
    checksum: str
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
