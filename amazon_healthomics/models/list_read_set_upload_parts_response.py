from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_upload_part_list_item import ReadSetUploadPartListItem, ReadSetUploadPartListItemDict


class ListReadSetUploadPartsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListReadSetUploadParts call. Used to get the next page of
    results."""

    parts: Optional[list[ReadSetUploadPartListItem]] = UNSET
    """An array of upload parts."""


class ListReadSetUploadPartsResponseDict(TypedDict):
    next_token: NotRequired[str]
    parts: NotRequired[list[ReadSetUploadPartListItemDict]]
