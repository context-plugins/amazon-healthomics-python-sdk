from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRunGroupResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The group's ARN."""

    id: Optional[str] = UNSET
    """The group's ID."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the run group."""


class CreateRunGroupResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
