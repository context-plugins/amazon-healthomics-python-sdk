from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VariantStoreRequestUpdateVariantStore(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description for the store."""


class VariantStoreRequestUpdateVariantStoreDict(TypedDict):
    description: NotRequired[str]
