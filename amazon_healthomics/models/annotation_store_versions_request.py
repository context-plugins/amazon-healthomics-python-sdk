from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_annotation_store_versions_filter import (
    ListAnnotationStoreVersionsFilter,
    ListAnnotationStoreVersionsFilterDict,
)


class AnnotationStoreVersionsRequest(SdkBaseModel):
    filter: Optional[ListAnnotationStoreVersionsFilter] = UNSET


class AnnotationStoreVersionsRequestDict(TypedDict):
    filter: NotRequired[ListAnnotationStoreVersionsFilterDict]
