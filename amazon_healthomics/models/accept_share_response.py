from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceptShareResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the resource share."""


class AcceptShareResponseDict(TypedDict):
    status: NotRequired[str]
