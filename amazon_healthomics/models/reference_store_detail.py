from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sse_config import SseConfig, SseConfigDict


class ReferenceStoreDetail(SdkBaseModel):
    arn: str
    """The store's ARN."""

    id: str
    """The store's ID."""

    name: Optional[str] = UNSET
    """The store's name."""

    description: Optional[str] = UNSET
    """The store's description."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    creation_time: str = Field(alias="creationTime")
    """When the store was created."""


class ReferenceStoreDetailDict(TypedDict):
    arn: str
    id: str
    name: NotRequired[str]
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    creation_time: str
