from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAnnotationStoreResponse(SdkBaseModel):
    status: str
    """The store's status."""


class DeleteAnnotationStoreResponseDict(TypedDict):
    status: str
