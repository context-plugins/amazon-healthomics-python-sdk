from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportReferenceSourceItem(SdkBaseModel):
    source_file: Optional[str] = Field(default=UNSET, alias="sourceFile")
    """The source file's location in Amazon S3."""

    status: str
    """The source's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The source's status message."""

    name: Optional[str] = UNSET
    """The source's name."""

    description: Optional[str] = UNSET
    """The source's description."""

    tags: Optional[dict[str, str]] = UNSET
    """The source's tags."""

    reference_id: Optional[str] = Field(default=UNSET, alias="referenceId")
    """The source's reference ID."""


class ImportReferenceSourceItemDict(TypedDict):
    source_file: NotRequired[str]
    status: str
    status_message: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    reference_id: NotRequired[str]
