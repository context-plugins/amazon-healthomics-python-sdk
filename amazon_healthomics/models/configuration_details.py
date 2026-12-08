from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfigurationDetails(SdkBaseModel):
    name: Optional[str] = UNSET
    """User-friendly name for the configuration."""

    arn: Optional[str] = UNSET
    """Unique resource identifier for the configuration."""

    uuid: Optional[str] = UNSET
    """Unique identifier for the configuration."""


class ConfigurationDetailsDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    uuid: NotRequired[str]
