from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict


class CreateVariantStoreResponse(SdkBaseModel):
    id: str
    """The store's ID."""

    reference: Optional[ReferenceItem] = UNSET
    """Exactly one member is set."""

    status: str
    """The store's status."""

    name: str
    """The store's name."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """When the store was created."""


class CreateVariantStoreResponseDict(TypedDict):
    id: str
    reference: NotRequired[ReferenceItemDict]
    status: str
    name: str
    creation_time: RFC3339DateTime
