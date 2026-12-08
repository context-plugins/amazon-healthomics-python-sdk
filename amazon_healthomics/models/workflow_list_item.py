from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WorkflowListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The workflow's ARN."""

    id: Optional[str] = UNSET
    """The workflow's ID."""

    name: Optional[str] = UNSET
    """The workflow's name."""

    status: Optional[str] = UNSET
    """The workflow's status."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The workflow's type."""

    digest: Optional[str] = UNSET
    """The workflow's digest."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """When the workflow was created."""

    metadata: Optional[dict[str, str]] = UNSET
    """Any metadata available for workflow. The information listed may vary depending on the workflow, and there may
    also be no metadata to return."""


class WorkflowListItemDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    type_: NotRequired[str]
    digest: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    metadata: NotRequired[dict[str, str]]
