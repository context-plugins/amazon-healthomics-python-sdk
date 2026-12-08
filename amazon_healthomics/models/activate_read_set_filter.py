from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActivateReadSetFilter(SdkBaseModel):
    status: Optional[str] = UNSET
    """The filter's status."""

    created_after: Optional[str] = Field(default=UNSET, alias="createdAfter")
    """The filter's start date."""

    created_before: Optional[str] = Field(default=UNSET, alias="createdBefore")
    """The filter's end date."""


class ActivateReadSetFilterDict(TypedDict):
    status: NotRequired[str]
    created_after: NotRequired[str]
    created_before: NotRequired[str]
