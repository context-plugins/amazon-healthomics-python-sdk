from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .annotation_store_version_item import AnnotationStoreVersionItem, AnnotationStoreVersionItemDict


class ListAnnotationStoreVersionsResponse(SdkBaseModel):
    annotation_store_versions: Optional[list[AnnotationStoreVersionItem]] = Field(
        default=UNSET, alias="annotationStoreVersions"
    )
    """Lists all versions of an annotation store."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specifies the pagination token from a previous request to retrieve the next page of results."""


class ListAnnotationStoreVersionsResponseDict(TypedDict):
    annotation_store_versions: NotRequired[list[AnnotationStoreVersionItemDict]]
    next_token: NotRequired[str]
