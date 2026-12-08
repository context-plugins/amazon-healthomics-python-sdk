from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .share_details import ShareDetails, ShareDetailsDict


class GetShareResponse(SdkBaseModel):
    share: Optional[ShareDetails] = UNSET


class GetShareResponseDict(TypedDict):
    share: NotRequired[ShareDetailsDict]
