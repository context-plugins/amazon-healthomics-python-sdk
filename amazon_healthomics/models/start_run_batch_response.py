from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartRunBatchResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier portion of the run batch ARN."""

    arn: Optional[str] = UNSET
    """The unique ARN of the run batch."""

    status: Optional[str] = UNSET
    """The initial status of the run batch. Returns CREATING while the batch is being initialized."""

    uuid: Optional[str] = UNSET
    """The universally unique identifier (UUID) for the run batch."""

    tags: Optional[dict[str, str]] = UNSET
    """Amazon Web Services tags associated with the run batch."""


class StartRunBatchResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    status: NotRequired[str]
    uuid: NotRequired[str]
    tags: NotRequired[dict[str, str]]
