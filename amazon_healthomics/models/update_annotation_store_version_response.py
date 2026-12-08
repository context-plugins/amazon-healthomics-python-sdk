from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateAnnotationStoreVersionResponse(SdkBaseModel):
    store_id: str = Field(alias="storeId")
    """The annotation store ID."""

    id: str
    """The annotation store version ID."""

    status: str
    """The status of an annotation store version."""

    name: str
    """The name of an annotation store."""

    version_name: str = Field(alias="versionName")
    """The name of an annotation store version."""

    description: str
    """The description of an annotation store version."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time stamp for when an annotation store version was created."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """The time stamp for when an annotation store version was updated."""


class UpdateAnnotationStoreVersionResponseDict(TypedDict):
    store_id: str
    id: str
    status: str
    name: str
    version_name: str
    description: str
    creation_time: RFC3339DateTime
    update_time: RFC3339DateTime
