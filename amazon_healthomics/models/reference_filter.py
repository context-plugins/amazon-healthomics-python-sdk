from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReferenceFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """A name to filter on."""

    md5: Optional[str] = UNSET
    """An MD5 checksum to filter on."""

    created_after: Optional[str] = Field(default=UNSET, alias="createdAfter")
    """The filter's start date."""

    created_before: Optional[str] = Field(default=UNSET, alias="createdBefore")
    """The filter's end date."""


class ReferenceFilterDict(TypedDict):
    name: NotRequired[str]
    md5: NotRequired[str]
    created_after: NotRequired[str]
    created_before: NotRequired[str]
