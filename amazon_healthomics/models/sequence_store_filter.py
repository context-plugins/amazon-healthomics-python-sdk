from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SequenceStoreFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name to filter on."""

    created_after: Optional[str] = Field(default=UNSET, alias="createdAfter")
    """The filter's start date."""

    created_before: Optional[str] = Field(default=UNSET, alias="createdBefore")
    """The filter's end date."""

    status: Optional[str] = UNSET
    """Filter results based on status."""

    updated_after: Optional[str] = Field(default=UNSET, alias="updatedAfter")
    """Filter results based on stores updated after the specified time."""

    updated_before: Optional[str] = Field(default=UNSET, alias="updatedBefore")
    """Filter results based on stores updated before the specified time."""


class SequenceStoreFilterDict(TypedDict):
    name: NotRequired[str]
    created_after: NotRequired[str]
    created_before: NotRequired[str]
    status: NotRequired[str]
    updated_after: NotRequired[str]
    updated_before: NotRequired[str]
