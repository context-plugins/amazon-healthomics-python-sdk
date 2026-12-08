from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict


class UpdateVariantStoreResponse(SdkBaseModel):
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


class UpdateVariantStoreResponseDict(TypedDict):
    id: str
    reference: ReferenceItemDict
    status: str
    name: str
    description: str
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
