from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRunCacheResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the run cache."""

    id: Optional[str] = UNSET
    """Identifier for the run cache."""

    status: Optional[str] = UNSET
    """Run cache status."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with this run cache."""


class CreateRunCacheResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
