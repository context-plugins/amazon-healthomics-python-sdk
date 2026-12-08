from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .multipart_read_set_upload_list_item import MultipartReadSetUploadListItem, MultipartReadSetUploadListItemDict


class ListMultipartReadSetUploadsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get the next page of
    results."""

    uploads: Optional[list[MultipartReadSetUploadListItem]] = UNSET
    """An array of multipart uploads."""


class ListMultipartReadSetUploadsResponseDict(TypedDict):
    next_token: NotRequired[str]
    uploads: NotRequired[list[MultipartReadSetUploadListItemDict]]
