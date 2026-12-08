from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReadSetUploadPartListFilter(SdkBaseModel):
    created_after: Optional[str] = Field(default=UNSET, alias="createdAfter")
    """Filters for read set uploads after a specified time."""

    created_before: Optional[str] = Field(default=UNSET, alias="createdBefore")
    """Filters for read set part uploads before a specified time."""


class ReadSetUploadPartListFilterDict(TypedDict):
    created_after: NotRequired[str]
    created_before: NotRequired[str]
