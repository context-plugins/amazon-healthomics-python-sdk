from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sse_config import SseConfig, SseConfigDict


class ReferencestoreRequest(SdkBaseModel):
    name: str
    """A name for the store."""

    description: Optional[str] = UNSET
    """A description for the store."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")
    tags: Optional[dict[str, str]] = UNSET
    """Tags for the store."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """To ensure that requests don't run multiple times, specify a unique token for each request."""


class ReferencestoreRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    sse_config: NotRequired[SseConfigDict]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
