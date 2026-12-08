from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .complete_read_set_upload_part_list_item import (
    CompleteReadSetUploadPartListItem,
    CompleteReadSetUploadPartListItemDict,
)


class SequencestoreUploadCompleteRequest(SdkBaseModel):
    parts: list[CompleteReadSetUploadPartListItem]
    """The individual uploads or parts of a multipart upload."""


class SequencestoreUploadCompleteRequestDict(TypedDict):
    parts: list[CompleteReadSetUploadPartListItemDict]
