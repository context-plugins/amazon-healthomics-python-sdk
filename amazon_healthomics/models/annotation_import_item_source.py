from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnnotationImportItemSource(SdkBaseModel):
    source: str
    """The source file's location in Amazon S3."""


class AnnotationImportItemSourceDict(TypedDict):
    source: str
