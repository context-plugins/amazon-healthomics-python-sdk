from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateShareResponse(SdkBaseModel):
    share_id: Optional[str] = Field(default=UNSET, alias="shareId")
    """The ID that HealthOmics generates for the share."""

    status: Optional[str] = UNSET
    """The status of the share."""

    share_name: Optional[str] = Field(default=UNSET, alias="shareName")
    """The name of the share."""


class CreateShareResponseDict(TypedDict):
    share_id: NotRequired[str]
    status: NotRequired[str]
    share_name: NotRequired[str]
