from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .annotation_store_item import AnnotationStoreItem, AnnotationStoreItemDict


class ListAnnotationStoresResponse(SdkBaseModel):
    annotation_stores: Optional[list[AnnotationStoreItem]] = Field(default=UNSET, alias="annotationStores")
    """A list of stores."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that's included if more results are available."""


class ListAnnotationStoresResponseDict(TypedDict):
    annotation_stores: NotRequired[list[AnnotationStoreItemDict]]
    next_token: NotRequired[str]
