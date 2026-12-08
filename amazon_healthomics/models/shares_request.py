from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class SharesRequest(SdkBaseModel):
    resource_owner: str = Field(alias="resourceOwner")
    """The account that owns the resource shares."""

    filter: Optional[Filter] = UNSET


class SharesRequestDict(TypedDict):
    resource_owner: str
    filter: NotRequired[FilterDict]
