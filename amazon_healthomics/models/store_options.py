from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tsv_store_options import TsvStoreOptions, TsvStoreOptionsDict


class StoreOptions(SdkBaseModel):
    """Exactly one member is set."""

    tsv_store_options: Optional[TsvStoreOptions] = Field(default=UNSET, alias="tsvStoreOptions")


class StoreOptionsDict(TypedDict):
    tsv_store_options: NotRequired[TsvStoreOptionsDict]
