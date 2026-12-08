from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetReferenceResponse(SdkBaseModel):
    payload: Optional[str] = UNSET
    """The reference file payload."""


class GetReferenceResponseDict(TypedDict):
    payload: NotRequired[str]
