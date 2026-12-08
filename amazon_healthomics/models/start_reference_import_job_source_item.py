from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartReferenceImportJobSourceItem(SdkBaseModel):
    source_file: str = Field(alias="sourceFile")
    """The source file's location in Amazon S3."""

    name: str
    """The source's name."""

    description: Optional[str] = UNSET
    """The source's description."""

    tags: Optional[dict[str, str]] = UNSET
    """The source's tags."""


class StartReferenceImportJobSourceItemDict(TypedDict):
    source_file: str
    name: str
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
