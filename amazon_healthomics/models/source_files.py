from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceFiles(SdkBaseModel):
    source1: str
    """The location of the first file in Amazon S3."""

    source2: Optional[str] = UNSET
    """The location of the second file in Amazon S3."""


class SourceFilesDict(TypedDict):
    source1: str
    source2: NotRequired[str]
