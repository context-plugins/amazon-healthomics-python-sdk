from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnnotationStoreVersionRequestUpdateAnnotationStoreVersion(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of an annotation store."""


class AnnotationStoreVersionRequestUpdateAnnotationStoreVersionDict(TypedDict):
    description: NotRequired[str]
