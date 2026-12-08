from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WorkflowVersionListItem(SdkBaseModel):
    arn: Optional[str] = UNSET
    """ARN of the workflow version."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="workflowId")
    """The workflow's ID."""

    version_name: Optional[str] = Field(default=UNSET, alias="versionName")
    """The name of the workflow version."""

    description: Optional[str] = UNSET
    """The description of the workflow version."""

    status: Optional[str] = UNSET
    """The status of the workflow version."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the workflow version."""

    digest: Optional[str] = UNSET
    """The digist of the workflow version."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The creation time of the workflow version."""

    metadata: Optional[dict[str, str]] = UNSET
    """Metadata for the workflow version."""


class WorkflowVersionListItemDict(TypedDict):
    arn: NotRequired[str]
    workflow_id: NotRequired[str]
    version_name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[str]
    type_: NotRequired[str]
    digest: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    metadata: NotRequired[dict[str, str]]
