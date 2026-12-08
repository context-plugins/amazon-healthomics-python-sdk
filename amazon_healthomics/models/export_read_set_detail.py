from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportReadSetDetail(SdkBaseModel):
    id: str
    """The set's ID."""

    status: str
    """The set's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The set's status message."""


class ExportReadSetDetailDict(TypedDict):
    id: str
    status: str
    status_message: NotRequired[str]
