from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_details import ConfigurationDetails, ConfigurationDetailsDict


class StartRunResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Unique resource identifier for the run."""

    id: Optional[str] = UNSET
    """The run's ID."""

    status: Optional[str] = UNSET
    """The run's status."""

    tags: Optional[dict[str, str]] = UNSET
    """The run's tags."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier for a run."""

    run_output_uri: Optional[str] = Field(default=UNSET, alias="runOutputUri")
    """The destination for workflow outputs."""

    configuration: Optional[ConfigurationDetails] = UNSET
    networking_mode: Optional[str] = Field(default=UNSET, alias="networkingMode")
    """Networking mode for the workflow run."""


class StartRunResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    uuid: NotRequired[str]
    run_output_uri: NotRequired[str]
    configuration: NotRequired[ConfigurationDetailsDict]
    networking_mode: NotRequired[str]
