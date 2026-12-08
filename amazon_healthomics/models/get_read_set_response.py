from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetReadSetResponse(SdkBaseModel):
    payload: Optional[str] = UNSET
    """The read set file payload."""


class GetReadSetResponseDict(TypedDict):
    payload: NotRequired[str]
