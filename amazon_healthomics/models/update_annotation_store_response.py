from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .store_options import StoreOptions, StoreOptionsDict


class UpdateAnnotationStoreResponse(SdkBaseModel):
    id: str
    """The store's ID."""

    reference: ReferenceItem
    """Exactly one member is set."""

    status: str
    """The store's status."""

    name: str
    """The store's name."""

    description: str
    """The store's description."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """When the store was created."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """When the store was updated."""

    store_options: Optional[StoreOptions] = Field(default=UNSET, alias="storeOptions")
    """Exactly one member is set."""

    store_format: Optional[str] = Field(default=UNSET, alias="storeFormat")
    """The annotation file format of the store."""


class UpdateAnnotationStoreResponseDict(TypedDict):
    id: str
    reference: ReferenceItemDict
    status: str
    name: str
    description: str
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
    store_options: NotRequired[StoreOptionsDict]
    store_format: NotRequired[str]
