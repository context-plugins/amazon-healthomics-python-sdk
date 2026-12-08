from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RunCacheRequestUpdateRunCache(SdkBaseModel):
    cache_behavior: Optional[str] = Field(default=UNSET, alias="cacheBehavior")
    """Update the default run cache behavior."""

    description: Optional[str] = UNSET
    """Update the run cache description."""

    name: Optional[str] = UNSET
    """Update the name of the run cache."""


class RunCacheRequestUpdateRunCacheDict(TypedDict):
    cache_behavior: NotRequired[str]
    description: NotRequired[str]
    name: NotRequired[str]
