from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .sse_config import SseConfig, SseConfigDict


class VariantStoreRequest(SdkBaseModel):
    reference: ReferenceItem
    """Exactly one member is set."""

    name: Optional[str] = UNSET
    """A name for the store."""

    description: Optional[str] = UNSET
    """A description for the store."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the store."""

    sse_config: Optional[SseConfig] = Field(default=UNSET, alias="sseConfig")


class VariantStoreRequestDict(TypedDict):
    reference: ReferenceItemDict
    name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    sse_config: NotRequired[SseConfigDict]
