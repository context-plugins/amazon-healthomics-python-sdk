from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAnnotationStoreVersionsFilter(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of an annotation store version."""


class ListAnnotationStoreVersionsFilterDict(TypedDict):
    status: NotRequired[str]
