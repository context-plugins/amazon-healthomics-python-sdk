from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .share_details import ShareDetails, ShareDetailsDict


class ListSharesResponse(SdkBaseModel):
    shares: list[ShareDetails]
    """The shares available and their metadata details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListSharesResponse call. Used to get the next page of
    results."""


class ListSharesResponseDict(TypedDict):
    shares: list[ShareDetailsDict]
    next_token: NotRequired[str]
