from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .read_set_upload_part_list_filter import ReadSetUploadPartListFilter, ReadSetUploadPartListFilterDict


class SequencestoreUploadPartsRequest(SdkBaseModel):
    part_source: str = Field(alias="partSource")
    """The source file for the upload part."""

    filter: Optional[ReadSetUploadPartListFilter] = UNSET


class SequencestoreUploadPartsRequestDict(TypedDict):
    part_source: str
    filter: NotRequired[ReadSetUploadPartListFilterDict]
