from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVariantStoreResponse(SdkBaseModel):
    status: str
    """The store's status."""


class DeleteVariantStoreResponseDict(TypedDict):
    status: str
