from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ConfigurationListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the configuration."""

    name: Optional[str] = UNSET
    """User-friendly name for the configuration."""

    description: Optional[str] = UNSET
    """Description for the configuration."""

    status: Optional[str] = UNSET
    """Current configuration status."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Configuration creation timestamp."""


class ConfigurationListItemDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
