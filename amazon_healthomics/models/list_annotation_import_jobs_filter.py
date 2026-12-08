from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAnnotationImportJobsFilter(SdkBaseModel):
    status: Optional[str] = UNSET
    """A status to filter on."""

    store_name: Optional[str] = Field(default=UNSET, alias="storeName")
    """A store name to filter on."""


class ListAnnotationImportJobsFilterDict(TypedDict):
    status: NotRequired[str]
    store_name: NotRequired[str]
