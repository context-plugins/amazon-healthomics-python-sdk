from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnnotationStoreVersionsDeleteRequest(SdkBaseModel):
    versions: list[str]
    """The versions of an annotation store to be deleted."""


class AnnotationStoreVersionsDeleteRequestDict(TypedDict):
    versions: list[str]
