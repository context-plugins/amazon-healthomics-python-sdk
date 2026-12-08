from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteShareResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the share being deleted."""


class DeleteShareResponseDict(TypedDict):
    status: NotRequired[str]
