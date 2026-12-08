from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActivateReadSetSourceItem(SdkBaseModel):
    read_set_id: str = Field(alias="readSetId")
    """The source's read set ID."""

    status: str
    """The source's status."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """The source's status message."""


class ActivateReadSetSourceItemDict(TypedDict):
    read_set_id: str
    status: str
    status_message: NotRequired[str]
