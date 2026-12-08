from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .version_options import VersionOptions, VersionOptionsDict


class CreateAnnotationStoreVersionResponse(SdkBaseModel):
    id: str
    """A generated ID for the annotation store"""

    version_name: str = Field(alias="versionName")
    """The name given to an annotation store version to distinguish it from other versions."""

    store_id: str = Field(alias="storeId")
    """The ID for the annotation store from which new versions are being created."""

    version_options: Optional[VersionOptions] = Field(default=UNSET, alias="versionOptions")
    """Exactly one member is set."""

    name: str
    """The name given to an annotation store version to distinguish it from other versions."""

    status: str
    """The status of a annotation store version."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time stamp for the creation of an annotation store version."""


class CreateAnnotationStoreVersionResponseDict(TypedDict):
    id: str
    version_name: str
    store_id: str
    version_options: NotRequired[VersionOptionsDict]
    name: str
    status: str
    creation_time: RFC3339DateTime
