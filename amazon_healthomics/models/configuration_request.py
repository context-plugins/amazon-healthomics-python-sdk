from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .run_configurations import RunConfigurations, RunConfigurationsDict


class ConfigurationRequest(SdkBaseModel):
    name: str
    """User-friendly name for the configuration."""

    description: Optional[str] = UNSET
    """Optional description for the configuration."""

    run_configurations: RunConfigurations = Field(alias="runConfigurations")
    tags: Optional[dict[str, str]] = UNSET
    """Optional tags for the configuration."""

    request_id: str = Field(alias="requestId")
    """Optional request idempotency token. If not specified, a universally unique identifier (UUID) will be
    automatically generated for the request."""


class ConfigurationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    run_configurations: RunConfigurationsDict
    tags: NotRequired[dict[str, str]]
    request_id: str
