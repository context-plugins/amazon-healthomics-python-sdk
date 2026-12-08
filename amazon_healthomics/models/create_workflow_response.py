from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateWorkflowResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The workflow's ARN."""

    id: Optional[str] = UNSET
    """The workflow's ID."""

    status: Optional[str] = UNSET
    """The workflow's status."""

    tags: Optional[dict[str, str]] = UNSET
    """The workflow's tags."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) value for this workflow."""


class CreateWorkflowResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    uuid: NotRequired[str]
