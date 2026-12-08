from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reference_item import ReferenceItem, ReferenceItemDict
from .store_options import StoreOptions, StoreOptionsDict


class CreateAnnotationStoreResponse(SdkBaseModel):
    id: str
    """The store's ID."""

    reference: Optional[ReferenceItem] = UNSET
    """Exactly one member is set."""

    store_format: Optional[str] = Field(default=UNSET, alias="storeFormat")
    """The annotation file format of the store."""

    store_options: Optional[StoreOptions] = Field(default=UNSET, alias="storeOptions")
    """Exactly one member is set."""

    status: str
    """The store's status."""

    name: str
    """The store's name."""

    version_name: str = Field(alias="versionName")
    """The name given to an annotation store version to distinguish it from other versions."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """When the store was created."""


class CreateAnnotationStoreResponseDict(TypedDict):
    id: str
    reference: NotRequired[ReferenceItemDict]
    store_format: NotRequired[str]
    store_options: NotRequired[StoreOptionsDict]
    status: str
    name: str
    version_name: str
    creation_time: RFC3339DateTime
