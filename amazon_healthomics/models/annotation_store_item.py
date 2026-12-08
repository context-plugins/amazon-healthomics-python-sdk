from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .sse_config import SseConfig, SseConfigDict


class AnnotationStoreItem(SdkBaseModel):
    id: str
    """The store's ID."""

    reference: ReferenceItem
    """Exactly one member is set."""

    status: str
    """The store's status."""

    store_arn: str = Field(alias="storeArn")
    """The store's ARN."""

    name: str
    """The store's name."""

    store_format: str = Field(alias="storeFormat")
    """The store's file format."""

    description: str
    """The store's description."""

    sse_config: SseConfig = Field(alias="sseConfig")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The store's creation time."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """When the store was updated."""

    status_message: str = Field(alias="statusMessage")
    """The store's status message."""

    store_size_bytes: int = Field(alias="storeSizeBytes")
    """The store's size in bytes."""


class AnnotationStoreItemDict(TypedDict):
    id: str
    reference: ReferenceItemDict
    status: str
    store_arn: str
    name: str
    store_format: str
    description: str
    sse_config: SseConfigDict
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
    status_message: str
    store_size_bytes: int
