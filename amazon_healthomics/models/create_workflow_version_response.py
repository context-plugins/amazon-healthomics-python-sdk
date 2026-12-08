from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateWorkflowVersionResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """ARN of the workflow version."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The workflow's ID."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The workflow version name."""

    status: Optional[str] = UNSET
    """The workflow version status."""

    tags: Optional[dict[str, str]] = UNSET
    """The workflow version's tags."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) value for this workflow version."""


class CreateWorkflowVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    workflow_id: NotRequired[str]
    version_name: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    uuid: NotRequired[str]
