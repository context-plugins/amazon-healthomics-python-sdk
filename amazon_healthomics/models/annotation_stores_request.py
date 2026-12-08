from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_annotation_stores_filter import ListAnnotationStoresFilter, ListAnnotationStoresFilterDict


class AnnotationStoresRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """IDs of stores to list."""

    filter: Optional[ListAnnotationStoresFilter] = UNSET


class AnnotationStoresRequestDict(TypedDict):
    ids: NotRequired[list[str]]
    filter: NotRequired[ListAnnotationStoresFilterDict]
