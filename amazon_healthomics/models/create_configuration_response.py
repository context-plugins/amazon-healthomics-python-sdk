from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .run_configurations_response import RunConfigurationsResponse, RunConfigurationsResponseDict


class CreateConfigurationResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the configuration."""

    uuid: Optional[str] = UNSET
    """Unique identifier for the configuration."""

    name: Optional[str] = UNSET
    """User-friendly name for the configuration."""

    description: Optional[str] = UNSET
    """Description for the configuration."""

    run_configurations: Optional[RunConfigurationsResponse] = Field(default=UNSET, alias="runConfigurations")
    status: Optional[str] = UNSET
    """Current configuration status."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """Configuration creation timestamp."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the configuration."""


class CreateConfigurationResponseDict(TypedDict):
    arn: NotRequired[str]
    uuid: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    run_configurations: NotRequired[RunConfigurationsResponseDict]
    status: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
