from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CompleteReadSetUploadPartListItem(SdkBaseModel):
    part_number: int = Field(alias="partNumber")
    """A number identifying the part in a read set upload."""

    part_source: str = Field(alias="partSource")
    """The source file of the part being uploaded."""

    checksum: str
    """A unique identifier used to confirm that parts are being added to the correct upload."""


class CompleteReadSetUploadPartListItemDict(TypedDict):
    part_number: int
    part_source: str
    checksum: str
