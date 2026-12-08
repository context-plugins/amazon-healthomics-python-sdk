from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnnotationStoreRequestUpdateAnnotationStore(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description for the store."""


class AnnotationStoreRequestUpdateAnnotationStoreDict(TypedDict):
    description: NotRequired[str]
