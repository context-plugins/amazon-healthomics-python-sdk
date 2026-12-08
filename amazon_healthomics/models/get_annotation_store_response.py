from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .sse_config import SseConfig, SseConfigDict
from .store_options import StoreOptions, StoreOptionsDict


class GetAnnotationStoreResponse(SdkBaseModel):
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

    description: str
    """The store's description."""

    sse_config: SseConfig = Field(alias="sseConfig")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """When the store was created."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """When the store was updated."""

    tags: dict[str, str]
    """The store's tags."""

    store_options: Optional[StoreOptions] = Field(default=UNSET, alias="storeOptions")
    """Exactly one member is set."""

    store_format: Optional[str] = Field(default=UNSET, alias="storeFormat")
    """The store's annotation file format."""

    status_message: str = Field(alias="statusMessage")
    """A status message."""

    store_size_bytes: int = Field(alias="storeSizeBytes")
    """The store's size in bytes."""

    num_versions: int = Field(alias="numVersions")
    """An integer indicating how many versions of an annotation store exist."""


class GetAnnotationStoreResponseDict(TypedDict):
    id: str
    reference: ReferenceItemDict
    status: str
    store_arn: str
    name: str
    description: str
    sse_config: SseConfigDict
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
    tags: dict[str, str]
    store_options: NotRequired[StoreOptionsDict]
    store_format: NotRequired[str]
    status_message: str
    store_size_bytes: int
    num_versions: int
