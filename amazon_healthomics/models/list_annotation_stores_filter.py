from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAnnotationStoresFilter(SdkBaseModel):
    status: Optional[str] = UNSET
    """A status to filter on."""


class ListAnnotationStoresFilterDict(TypedDict):
    status: NotRequired[str]
